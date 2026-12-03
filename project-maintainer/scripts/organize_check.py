"""Record an ORGANIZE baseline and check the resulting filesystem; never move project files."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import stat
import sys


def need(condition, message):
    if not condition:
        raise ValueError(message)


def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def save(path, value):
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)


def location(root, name, allow_root=False):
    parts = PurePosixPath(name)
    need(not parts.is_absolute() and parts.as_posix() == name and ".." not in parts.parts
         and ":" not in name and "\\" not in name and (allow_root or name != "."), f"invalid relative path: {name}")
    path = root / name
    for item in (*path.parents, path):
        if item == root or root not in item.parents:
            continue
        try:
            attributes = item.lstat()
        except FileNotFoundError:
            continue
        need(not stat.S_ISLNK(attributes.st_mode) and
             not getattr(attributes, "st_file_attributes", 0) & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400),
             f"linked or reparse path: {name}")
    return path


def digest(path):
    with path.open("rb") as file:
        result = hashlib.sha256()
        for block in iter(lambda: file.read(1024 * 1024), b""):
            result.update(block)
    return result.hexdigest()


def snapshot(root, name, excluded=()):
    path = location(root, name)
    need(path.exists(), f"missing: {name}")
    if path.is_file():
        return {"kind": "file", "entries": {".": digest(path)} if "." not in excluded else {}}
    need(path.is_dir(), f"unsupported path: {name}")
    entries = {}
    stack = [path]
    while stack:
        for item in stack.pop().iterdir():
            location(root, item.relative_to(root).as_posix())
            key = item.relative_to(path).as_posix()
            if item.is_dir():
                entries[key] = None
                stack.append(item)
            else:
                need(item.is_file(), f"unsupported file: {item}")
                if key not in excluded:
                    entries[key] = digest(item)
    return {"kind": "directory", "entries": entries}


def unique(rows, field):
    keys = [row[field] for row in rows]
    need(all(isinstance(key, str) and key.strip() for key in keys), f"empty {field}")
    need(len(keys) == len(set(keys)), f"duplicate {field}")
    return {row[field]: row for row in rows}


def validate(root, plan):
    need(plan["scope"].strip(), "scope is required")
    projects = unique(plan["projects"], "id")
    items = unique(plan["items"], "id")
    checks = unique(plan["checks"], "id")
    need(projects and items and checks, "projects, items and checks are required")
    need(not items.keys() & checks.keys(), "item and check IDs overlap")
    targets = [location(root, project["target"], allow_root=True) for project in projects.values()]
    need(len(set(targets)) == len(targets), "duplicate project roots")
    for project in projects.values():
        need(project["current"].strip(), "each project needs its current location")
        need(project["tree"].strip(), "each project needs a target directory tree")
    for check in checks.values():
        need(check["criterion"].strip(), "empty acceptance check")
    moves = 0
    for item in items.values():
        action, source, project = item["action"], item["source"], item["project"]
        need(project in projects or project == "shared" or (project == "unknown" and action == "retain"), f"unknown project: {project}")
        source_path = location(root, source)
        need(action in {"move", "copy", "retain", "remove"}, f"invalid action: {action}")
        need(isinstance(item["references"], list), "references must be a list")
        need(isinstance(item["edits"], list) and all(isinstance(edit, str) for edit in item["edits"]),
             "edits must be an explicit list")
        if action in {"copy", "retain", "remove"}:
            need(item["reason"].strip(), f"{action} needs a specific reason")
        if action in {"move", "copy"}:
            target = location(root, item["target"])
            need(target != source_path and source_path not in target.parents and target not in source_path.parents,
                 "source and target must be separate")
            if project in projects:
                need(location(root, projects[project]["target"], allow_root=True) in target.parents,
                     f"target outside project root: {item['id']}")
        else:
            need("target" not in item, f"{action} has no target")
        if action in {"copy", "remove"}:
            need(not item["edits"], f"{action} cannot declare content edits")
        moves += action == "move"
    need(plan["objective"] in {"reshape", "already-organized"}, "invalid objective")
    need((moves > 0) == (plan["objective"] == "reshape"), "reshape requires a planned move")
    if plan["objective"] == "already-organized":
        need(all(item["action"] == "retain" for item in items.values()), "already-organized is retain-only")
    for field in ("source", "target"):
        paths = [location(root, row[field]) for row in items.values() if field in row]
        need(len(set(paths)) == len(paths), f"duplicate {field} paths")
        need(not any(first in second.parents for first in paths for second in paths),
             f"overlapping {field} groups")
    return items, checks


DECISIONS = {
    "retain": "retain", "move": "move", "merge": "move", "archive": "move",
    "copy": "copy", "cleanup": "remove", "investigate": None, "defer": None,
}


def coverage(root, survey_roots, covered):
    """Find uncovered entries without descending into a classified group."""
    groups = {location(root, name) for name in covered}
    ancestors = {ancestor for group in groups for ancestor in group.parents}
    missing = []
    stack = [location(root, name, allow_root=True) for name in survey_roots]
    while stack:
        path = stack.pop()
        if path in groups or groups.intersection(path.parents):
            continue
        if not path.exists():
            continue
        location(root, path.relative_to(root).as_posix(), allow_root=True)
        if path.is_dir() and path in ancestors:
            stack.extend(path.iterdir())
        else:
            missing.append(path.relative_to(root).as_posix())
    return sorted(missing)


def inventory_for(root, plan, items):
    survey = plan["survey_roots"]
    need(isinstance(survey, list) and survey, "survey_roots must list the authorized survey scope")
    survey_paths = [location(root, name, allow_root=True) for name in survey]
    need(len(set(survey_paths)) == len(survey_paths), "duplicate survey root")
    rows = unique(plan["inventory"], "path")
    item_sources = {item["source"]: item for item in items.values()}
    for name, row in rows.items():
        path = location(root, name)
        need(any(scope == path or scope in path.parents for scope in survey_paths),
             f"inventory path outside survey roots: {name}")
        need(row["purpose"].strip() and row["basis"].strip(), f"missing purpose or basis: {name}")
        need(isinstance(row["issues"], list) and all(isinstance(issue, str) and issue.strip()
             for issue in row["issues"]), f"invalid issues: {name}")
        need(row["project"] in {project["id"] for project in plan["projects"]} | {"shared", "unknown"},
             f"unknown inventory project: {name}")
        decision = row["decision"]
        need(decision in DECISIONS, f"unknown inventory decision: {name}")
        item = item_sources.get(name)
        if DECISIONS[decision] is None:
            need(item is None, f"unresolved inventory group cannot have a completed action: {name}")
        else:
            need(item and item["action"] == DECISIONS[decision] and item["project"] == row["project"],
                 f"inventory decision has no matching plan item: {name}")
    need(item_sources.keys() <= rows.keys(), "plan item absent from inventory")
    paths = [location(root, name) for name in rows]
    path_set = set(paths)
    need(not any(path_set.intersection(path.parents) for path in paths), "overlapping inventory groups")
    return rows


def check_survey_baseline(root, plan, rows):
    for name in plan["survey_roots"]:
        need(location(root, name, allow_root=True).exists(), f"missing survey root: {name}")
    for name in rows:
        need(location(root, name).exists(), f"missing inventory group: {name}")
    missing = coverage(root, plan["survey_roots"], rows)
    need(not missing, "unclassified source entries: " + ", ".join(missing))


def baseline(root, item):
    initial = snapshot(root, item["source"])
    for edit in item["edits"]:
        need(edit in initial["entries"] and initial["entries"][edit] is not None,
             f"planned edit absent from baseline: {edit}")
    if item["action"] in {"move", "copy"}:
        need(not location(root, item["target"]).exists(), f"target already exists: {item['target']}")
    return initial


def run(args):
    root = Path(os.path.abspath(args.root))
    attributes = root.lstat()
    need(stat.S_ISDIR(attributes.st_mode) and
         not getattr(attributes, "st_file_attributes", 0) & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400),
         "migration root must be a real directory")
    state_path = args.state.resolve()
    need(root not in state_path.parents, "keep state outside the migration root")
    plan = load(args.plan)
    items, checks = validate(root, plan)
    inventory = inventory_for(root, plan, items)
    if args.command == "seal":
        need(not state_path.exists(), "state already exists; use revise to amend")
        check_survey_baseline(root, plan, inventory)
        state_path.parent.mkdir(parents=True, exist_ok=True)
        save(state_path, {"plan": plan, "baseline": {key: baseline(root, item) for key, item in items.items()},
                          "root": str(root), "records": {}, "revisions": [], "begun": False})
        print(f"PLAN sealed: {len(items)} groups, {len(checks)} acceptance checks")
        return 0

    need(state_path.is_file(), "no sealed PLAN")
    state = load(state_path)
    need(state["root"] == str(root), "wrong workspace for sealed PLAN")
    if args.command == "revise":
        need(args.evidence and args.evidence.strip(), "revision requires a reason")
        old = state["plan"]
        previous_inventory = unique(old["inventory"], "path")
        need(previous_inventory.keys() <= inventory.keys(), "cannot drop surveyed groups")
        for name, row in previous_inventory.items():
            need(set(row["issues"]) <= set(inventory[name]["issues"]), f"cannot delete discovered issues: {name}")
        for field in ("scope", "objective", "survey_roots"):
            need(plan[field] == old[field], f"cannot change sealed {field}")
        for field in ("projects", "checks", "items"):
            previous = unique(old[field], "id")
            current = unique(plan[field], "id")
            need(previous.keys() <= current.keys(), f"cannot drop sealed {field}")
            for key, before in previous.items():
                after = current[key]
                if field == "items":
                    for invariant in ("source", "action", "project", "edits"):
                        need(before[invariant] == after[invariant], f"cannot change {key}.{invariant}")
                    if before != after:
                        need(baseline(root, after) == state["baseline"][key],
                             f"restore original group before revising: {key}")
                elif field == "checks":
                    need(before == after, f"cannot replace acceptance check: {key}")
        for key in items.keys() - state["baseline"].keys():
            state["baseline"][key] = baseline(root, items[key])
        state["revisions"].append({"reason": args.evidence, "previous_plan": old})
        state["plan"] = plan
        state["records"] = {}
        save(state_path, state)
        print("PLAN revision recorded; all groups and acceptance checks need fresh evidence")
        return 0

    need(plan == state["plan"], "PLAN differs from sealed baseline; use revise")
    if args.command == "begin":
        need(not state["begun"], "EXECUTE already begun; inspect recorded state before resuming")
        for key, item in items.items():
            need(baseline(root, item) == state["baseline"][key], f"changed before EXECUTE: {key}")
        check_survey_baseline(root, plan, inventory)
        state["begun"] = True
        save(state_path, state)
        print("EXECUTE enabled")
        return 0

    need(state["begun"], "begin EXECUTE before recording or verifying")
    if args.command == "record":
        need(args.id in items or args.id in checks, "unknown item/check ID")
        need(args.status and args.evidence and args.evidence.strip(), "status and evidence required")
        state["records"][args.id] = {"status": args.status, "evidence": args.evidence}
        save(state_path, state)
        return 0

    failures = []
    for name, row in inventory.items():
        if DECISIONS[row["decision"]] is None:
            failures.append(f"unresolved inventory group: {name} ({row['decision']})")
    final_paths = [item.get("target", item["source"]) for item in items.values()
                   if item["action"] != "remove"]
    final_paths.extend(item["source"] for item in items.values() if item["action"] == "copy")
    final_paths.extend(name for name, row in inventory.items() if DECISIONS[row["decision"]] is None)
    final_scopes = set(plan["survey_roots"]) | {project["target"] for project in plan["projects"]}
    failures.extend(f"unclassified final entry: {name}"
                    for name in coverage(root, final_scopes, final_paths))
    for project in plan["projects"]:
        if not location(root, project["target"], allow_root=True).is_dir():
            failures.append(f"missing project root: {project['target']}")
    for key in items.keys() | checks.keys():
        record = state["records"].get(key, {})
        if record.get("status") != "done" or not record.get("evidence", "").strip():
            failures.append(f"open item/check: {key}")
    for key, item in items.items():
        try:
            action = item["action"]
            source = location(root, item["source"])
            if action in {"move", "remove"}:
                need(not source.exists(), "original path still exists")
            if action == "remove":
                continue
            expected = state["baseline"][key]
            if action == "copy":
                need(snapshot(root, item["source"]) == expected, "authoritative original changed")
            target = item.get("target", item["source"])
            actual = snapshot(root, target)
            for edit in item["edits"]:
                need(edit in actual["entries"] and actual["entries"][edit] is not None,
                     f"planned refactored file missing: {edit}")
                del actual["entries"][edit]
            filtered = {name: value for name, value in expected["entries"].items()
                        if name not in item["edits"]}
            need(actual["kind"] == expected["kind"] and actual["entries"] == filtered,
                 "directory layout or unedited bytes differ from baseline")
        except (ValueError, OSError) as error:
            failures.append(f"{key}: {error}")
    if failures:
        for failure in sorted(failures):
            print(f"INCOMPLETE: {failure}")
        return 1
    result = "STRUCTURE VERIFIED" if plan["objective"] == "reshape" else "NO REORGANIZATION REQUIRED"
    print(f"{result}: {len(items)} groups, {len(checks)} recorded acceptance checks")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("seal", "begin", "record", "verify", "revise"))
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--state", type=Path, required=True)
    parser.add_argument("--id")
    parser.add_argument("--status", choices=("pending", "done", "blocked"))
    parser.add_argument("--evidence")
    try:
        return run(parser.parse_args())
    except (ValueError, TypeError, KeyError, AttributeError, OSError) as error:
        print(f"INVALID: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())