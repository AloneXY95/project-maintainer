import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

base = Path(__file__).resolve().parent
root = base / "workspace"
backup = base / "recovery"
rollback = base / "rollback"
tool = base.parent.parent / "project-maintainer/scripts/organize_check.py"


def put(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(value, encoding="utf-8")


def store(name, value):
    put(base / name, json.dumps(value, indent=2, ensure_ascii=False))


def hash_file(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def manifest(directory):
    return {p.relative_to(directory).as_posix(): hash_file(p)
            for p in sorted(directory.rglob("*")) if p.is_file()}


def tree(directory):
    return [p.relative_to(directory).as_posix() + ("/" if p.is_dir() else "")
            for p in sorted(directory.rglob("*"))]


def gate(command, *arguments):
    invocation = [sys.executable, str(tool), command, "--root", str(root),
                  "--plan", str(base / "plan.json"), "--state", str(base / "state.json"), *arguments]
    result = subprocess.run(invocation, capture_output=True, text=True)
    with (base / "gates.txt").open("a", encoding="utf-8") as log:
        log.write(f"{command} {' '.join(arguments)} exit={result.returncode}\n{result.stdout}{result.stderr}")
    result.check_returncode()
    return result.stdout


def verify_references(directory):
    links = []
    for readme in sorted(directory.glob("*/README.md")):
        for target in re.findall(r"\]\(([^)]+)\)", readme.read_text(encoding="utf-8")):
            resolved = (readme.parent / target).resolve()
            assert resolved.is_file() and directory in resolved.parents
            links.append((readme.parent.name, hash_file(resolved)))
    return links


root.mkdir()
fixture = {
    "catalog/README.md": "# Closed Catalog\n[Signed Catalog](outputs/catalog.txt)\n[Build log](output/build.log)\n",
    "stock/README.md": "# Closed Stock\n[Signed Stock](../catalog/outputs/stock.txt)\n[Retired draft](../catalog/output/stock-early.txt)\n[CLI](../catalog/tasks/stock_cli.py)\n",
    "catalog/output/build.log": "Catalog build provenance, signed version entered as C-32.\n",
    "catalog/output/stock-early.txt": "Stock trial S-11. Superseded by signed S-12.\n",
    "catalog/outputs/catalog.txt": "Signed Catalog C-32\n",
    "catalog/outputs/stock.txt": "Signed Stock S-12\n",
    "catalog/tasks/stock_cli.py": "print('Stock count check: 12')\n",
    "stock/exports/stock-copy.txt": "Signed Stock S-12\n",
    "stock/raw/source.txt": "Stock input 12\n",
    "stock/spill/batch/BATCH.md": "Stock S-12 readings, 1024 text records, one sequential reading per file.\n",
}
for name, content in fixture.items():
    put(root / name, content)
for index in range(1024):
    put(root / f"stock/spill/batch/reading-{index:04}.txt", f"Stock S-12 reading {index:04}\n")

assert hash_file(root / "stock/exports/stock-copy.txt") == hash_file(root / "catalog/outputs/stock.txt")
assert not any("stock-copy" in (root / name).read_text() for name in ("catalog/README.md", "stock/README.md"))
batch = root / "stock/spill/batch"
assert len(list(batch.glob("reading-*.txt"))) == 1024
assert all((batch / f"reading-{index:04}.txt").read_text() == f"Stock S-12 reading {index:04}\n"
           for index in range(1024))
before = manifest(root)
before_tree = tree(root)
links_before = verify_references(root)
cli_before = subprocess.check_output([sys.executable, "-B", str(root / "catalog/tasks/stock_cli.py")], text=True)

# Source, destination, owning project, decision, purpose, issue, basis.
groups = [
    ("catalog/README.md", None, "catalog", "retain", "Project navigation", "", "Catalog closeout and links belong to this root."),
    ("stock/README.md", None, "stock", "retain", "Project navigation", "", "Stock closeout identifies canonical result, early draft and CLI."),
    ("catalog/output/build.log", "catalog/evidence/build.log", "catalog", "move", "Build provenance", "Process log mixed with unrelated Stock draft.", "Contents mention Catalog C-32 and Catalog README links it as the build log."),
    ("catalog/output/stock-early.txt", "stock/history/stock-early.txt", "stock", "archive", "Superseded early result", "Stock draft in Catalog project.", "Stock README lists it as retired; contents identify S-11 superseded by S-12."),
    ("catalog/outputs/catalog.txt", "catalog/deliverables/catalog.txt", "catalog", "move", "Current signed deliverable", "Published alongside unrelated Stock result.", "Catalog README labels it signed; contents say C-32."),
    ("catalog/outputs/stock.txt", "stock/deliverables/stock.txt", "stock", "move", "Canonical signed deliverable", "Current Stock deliverable in Catalog project.", "Stock closeout links this S-12 file as its signed source."),
    ("catalog/tasks/stock_cli.py", "stock/code/stock_cli.py", "stock", "move", "Stock CLI", "Stock code in Catalog project.", "Stock closeout links it and offline output reports Stock count."),
    ("stock/exports/stock-copy.txt", "stock/history/stock-copy.txt", "stock", "archive", "Historical distribution duplicate", "Byte-identical extra copy outside deliverables.", "SHA-256 equals canonical result; current closeouts link canonical source only. Preserve historical distribution copy."),
    ("stock/raw/source.txt", None, "stock", "retain", "Raw input", "", "Contents identify Stock input and raw directory suits its role."),
    ("stock/spill/batch", "stock/raw/batch", "stock", "move", "Homogeneous Stock data", "Raw Stock data outside its raw directory.", "BATCH.md and all 1,024 records identify Stock S-12; verified contents as one homogeneous group."),
]
projects = []
for name in ("catalog", "stock"):
    paths = [target or source for source, target, project, *_ in groups if project == name]
    projects.append({"id": name, "target": name, "current": f"{name}/ plus source groups in plan", "tree": "\n".join(paths)})
items = []
inventory = []
for index, (source, target, project, decision, purpose, issue, basis) in enumerate(groups, 1):
    inventory.append({"path": source, "project": project, "purpose": purpose, "decision": decision,
                      "issues": [issue] if issue else [], "basis": basis})
    item = {"id": f"group-{index:02}", "source": source, "project": project,
            "action": "move" if target else "retain", "edits": ["."] if source.endswith("README.md") else [],
            "references": [f"{project}/README.md"] if source in fixture and not source.endswith("README.md") else []}
    if target:
        item["target"] = target
    else:
        item["reason"] = basis
    items.append(item)
checks = [
    {"id": "layout", "criterion": "Both existing roots purged of mixed roles and each has a canonical deliverable."},
    {"id": "links", "criterion": "All local links resolve to their original payload and CLI output holds."},
    {"id": "rollback", "criterion": "Full inverse migration restores byte hashes and directory tree on copy."},
]
plan = {"scope": "Entire synthetic workspace with existing Catalog and Stock projects", "objective": "reshape",
        "survey_roots": ["."], "projects": projects, "items": items, "inventory": inventory, "checks": checks}
store("plan.json", plan)
put(base / "before-tree.txt", "\n".join(before_tree))
gate("seal")
shutil.copytree(root, backup)
assert manifest(backup) == before and tree(backup) == before_tree
gate("begin")
moves = {source: target for source, target, *_ in groups if target}
for source, target in moves.items():
    (root / target).parent.mkdir(parents=True, exist_ok=True)
    (root / source).rename(root / target)
    with (base / "applied.jsonl").open("a", encoding="utf-8") as log:
        log.write(json.dumps({"source": source, "target": target}) + "\n")
for path in sorted((p for p in root.rglob("*") if p.is_dir()), key=lambda p: len(p.parts), reverse=True):
    if not any(path.iterdir()):
        path.rmdir()
for name in ("catalog/README.md", "stock/README.md"):
    path = root / name
    def relocate(match):
        old_name = (path.parent / match[1]).resolve().relative_to(root).as_posix()
        return "](" + os.path.relpath(root / moves.get(old_name, old_name), path.parent).replace(os.sep, "/") + ")"
    put(path, re.sub(r"\]\(([^)]+)\)", relocate, path.read_text(encoding="utf-8")))
after = manifest(root)
expected = {}
for source, value in before.items():
    new_path = moves.get(source, source)
    for old, target in moves.items():
        if source.startswith(old + "/"):
            new_path = target + source[len(old):]
            break
    expected[new_path] = value
assert set(after) == set(expected)
assert {name for name in after if after[name] != expected[name]} == {"catalog/README.md", "stock/README.md"}
assert set((root / "catalog").iterdir()) == {root / "catalog" / name for name in ("README.md", "deliverables", "evidence")}
assert set((root / "stock").iterdir()) == {root / "stock" / name for name in ("README.md", "deliverables", "code", "history", "raw")}
assert len(list((root / "stock/deliverables").iterdir())) == len(list((root / "catalog/deliverables").iterdir())) == 1
assert after["stock/deliverables/stock.txt"] == after["stock/history/stock-copy.txt"]
assert verify_references(root) == links_before
assert subprocess.check_output([sys.executable, "-B", str(root / "stock/code/stock_cli.py")], text=True) == cli_before

shutil.copytree(root, rollback)
for source, target in reversed(list(moves.items())):
    (rollback / source).parent.mkdir(parents=True, exist_ok=True)
    (rollback / target).rename(rollback / source)
for path in sorted((p for p in rollback.rglob("*") if p.is_dir()), key=lambda p: len(p.parts), reverse=True):
    if not any(path.iterdir()):
        path.rmdir()
for name in ("catalog/README.md", "stock/README.md"):
    shutil.copy2(backup / name, rollback / name)
assert manifest(rollback) == before and tree(rollback) == before_tree
assert verify_references(rollback) == links_before
put(base / "after-tree.txt", "\n".join(tree(root)))
store("verification.json", {"files": len(before), "groups": len(items), "moves": len(moves),
                            "moved_files": sum(name in moves or any(name.startswith(old + "/") for old in moves) for name in before),
                            "unchanged_payloads": len(before) - 2, "homogeneous_files": 1025, "links": len(links_before),
                            "rollback_exact": True, "cli_output": cli_before.strip()})
for row in items + checks:
    gate("record", "--id", row["id"], "--status", "done", "--evidence", "Checked using exercise.py, verification.json and actual trees")
print(gate("verify"), end="")
