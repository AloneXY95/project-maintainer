from copy import deepcopy
import json
from pathlib import Path
import shutil
import subprocess
import sys

here = Path(__file__).parent
tool = here.parents[1] / "project-maintainer/scripts/organize_check.py"
rows = [
    ("alpha/README.md", "alpha", "retain", "current inventory project instructions", [], None),
    ("beta/README.md", "beta", "retain", "current label study instructions", [], None),
    ("alpha/output/beta-early", "beta", "archive", "signed early label results", ["wrong project"], "beta/archive/early"),
    ("alpha/output/draft.txt", "alpha", "retain", "experiment draft; input for local notes", [], None),
    ("alpha/outputs/formal.txt", "alpha", "move", "approved Alpha report", ["formal location"], "alpha/deliverables/formal.txt"),
    ("alpha/outputs/beta-report.txt", "beta", "move", "approved Beta report", ["wrong project"], "beta/deliverables/report.txt"),
    ("alpha/code/beta.py", "beta", "move", "Beta input-processing code", ["wrong project"], "beta/code/beta.py"),
    ("alpha/samples", "alpha", "retain", "128 uniformly named synthetic observation files", [], None),
    ("beta/export-copy.txt", "beta", "cleanup", "verified redundant reproducible duplicate", ["duplicate"], None),
]


def plan():
    result = {"scope": "all of both existing project roots", "survey_roots": ["."], "objective": "reshape",
              "projects": [{"id": key, "current": key, "target": key, "tree": f"{key}/code,archive,deliverables"}
                           for key in ("alpha", "beta")],
              "checks": [{"id": "review", "criterion": "review roles and duplicates across both projects"}],
              "inventory": [], "items": []}
    for n, (source, project, decision, purpose, issues, target) in enumerate(rows):
        result["inventory"].append({"path": source, "project": project, "purpose": purpose,
                                    "issues": issues, "decision": decision, "basis": purpose})
        item = {"id": f"g{n}", "source": source, "project": project, "edits": [], "references": []}
        item["action"] = {"archive": "move", "cleanup": "remove"}.get(decision, decision)
        if target:
            item["target"] = target
        else:
            item["reason"] = purpose
        result["items"].append(item)
    return result


def write_plan(case, data):
    (case / "plan.json").write_text(json.dumps(data), encoding="utf-8")


def setup(name, data):
    case = here / name
    root = case / "workspace"
    files = {
        "alpha/README.md": "Alpha inventory", "beta/README.md": "Beta labels",
        "alpha/output/beta-early/evidence.txt": "Beta signed run 1",
        "alpha/output/draft.txt": "working notes for Alpha",
        "alpha/outputs/formal.txt": "Alpha approved v2",
        "alpha/outputs/beta-report.txt": "Beta approved v3",
        "alpha/code/beta.py": "print('Beta labels')\n",
        "beta/export-copy.txt": "Beta approved v3",
    }
    files.update({f"alpha/samples/{n:03}.txt": f"Alpha sample {n}" for n in range(128)})
    for name, body in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body, encoding="utf-8")
    write_plan(case, data)
    return case


def cli(case, action, expected=0, match="", extra=()):
    run = subprocess.run([sys.executable, "-X", "utf8", "-B", str(tool), action,
                          "--root", str(case / "workspace"), "--plan", str(case / "plan.json"),
                          "--state", str(case / "state.json"), *extra], capture_output=True, text=True)
    assert run.returncode == expected and match in run.stdout + run.stderr, (
        case.name, action, run.returncode, run.stdout, run.stderr)
    return run.stdout.strip()


def execute(case, data):
    root = case / "workspace"
    for item in data["items"]:
        source = root / item["source"]
        if item["action"] == "move":
            target = root / item["target"]
            target.parent.mkdir(parents=True, exist_ok=True)
            source.rename(target)
        if item["action"] == "remove":
            assert source.read_bytes() == (root / "beta/deliverables/report.txt").read_bytes()
            source.unlink()
    for name in ("alpha/code", "alpha/outputs"):
        path = root / name
        if path.is_dir() and not list(path.iterdir()):
            path.rmdir()


def record_all(case, data):
    for row in data["items"] + data["checks"]:
        cli(case, "record", extra=("--id", row["id"], "--status", "done", "--evidence", "test fixture"))


full = plan()
normal = setup("normal", full)
cli(normal, "seal")
cli(normal, "begin")
execute(normal, full)
record_all(normal, full)
assert len(list((normal / "workspace/alpha/samples").iterdir())) == 128
assert (normal / "workspace/beta/archive/early/evidence.txt").read_text() == "Beta signed run 1"
assert (normal / "workspace/beta/deliverables/report.txt").read_text() == "Beta approved v3"
print(cli(normal, "verify", match="STRUCTURE VERIFIED"))
(normal / "workspace/alpha/unclassified.txt").write_text("new uncovered result")
cli(normal, "verify", 1, "unclassified final entry: alpha/unclassified.txt")
(normal / "workspace/alpha/unclassified.txt").unlink()
(normal / "workspace/alpha/samples/000.txt").write_text("bad integrity")
cli(normal, "verify", 1, "unedited bytes differ")
print("final uncovered entry and integrity drift rejected")

partial = deepcopy(full)
partial["items"].pop(2)
known = partial["inventory"][2]
known["decision"] = "defer"
known["basis"] = "known Beta evidence but placement pending"
pending = setup("known-open", partial)
cli(pending, "seal")
cli(pending, "begin")
execute(pending, partial)
record_all(pending, partial)
cli(pending, "verify", 1, "unresolved inventory group: alpha/output/beta-early")
bad_revision = deepcopy(partial)
bad_revision["inventory"].pop(2)
write_plan(pending, bad_revision)
cli(pending, "revise", 2, "cannot drop surveyed groups", ("--evidence", "bad scope reduction"))
print("all planned moves pass individually, but known deferred group blocks whole verification")

omitted = deepcopy(bad_revision)
missing = setup("omitted-before-seal", omitted)
cli(missing, "seal", 2, "unclassified source entries: alpha/output/beta-early")
execute(missing, omitted)
cli(missing, "verify", 2, "no sealed PLAN")
print("omitted wrong-project group blocks seal; completing subset cannot verify")

mismatch = deepcopy(full)
mismatch["items"].pop(2)
unbound = setup("unbound-inventory", mismatch)
cli(unbound, "seal", 2, "inventory decision has no matching plan item: alpha/output/beta-early")
print("inventory decision without a plan item rejected")

drift = setup("drift-before-begin", full)
cli(drift, "seal")
(drift / "workspace/beta/new.txt").write_text("new file")
cli(drift, "begin", 2, "unclassified source entries: beta/new.txt")
print("new uncovered item between seal and begin rejected")