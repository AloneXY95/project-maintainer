"""Run the existing synthetic suites in disposable directories; no model/API calls."""
from pathlib import Path
import argparse
import os
import shutil
import subprocess
import sys
import tempfile

repo = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--work-dir", help="Optional writable parent for temporary test directories")
args = parser.parse_args()
with tempfile.TemporaryDirectory(prefix="project-maintainer-tests-", dir=args.work_dir) as directory:
    sandbox = Path(directory)
    shutil.copytree(repo / "project-maintainer", sandbox / "project-maintainer")
    env = dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
    for suite, script in (("coverage-v8-forward", "exercise.py"),
                          ("coverage-v8-final", "verify_inventory.py")):
        target = sandbox / "tests" / suite
        target.mkdir(parents=True)
        shutil.copy2(repo / "tests" / suite / script, target / script)
        result = subprocess.run([sys.executable, "-X", "utf8", "-B", str(target / script)],
                                capture_output=True, text=True, encoding="utf-8", env=env)
        output = (result.stdout + result.stderr).replace(str(sandbox), "<TEMP>")
        print(f"[{suite}] exit={result.returncode}\n{output}", end="")
        if result.returncode:
            log = target / "gates.txt"
            if log.is_file():
                print(log.read_text(encoding="utf-8").replace(str(sandbox), "<TEMP>"))
            raise SystemExit(result.returncode)
    print("Both existing synthetic suites passed.")
