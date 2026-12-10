"""Objective checks for the cost-of-relearning tasks. Usage: check.py TASK RUN_DIR ORIGINAL_DIR -> 'yes|detail' or 'no|detail'."""
import filecmp, re, shutil, subprocess, sys, tempfile
from pathlib import Path

def run(cmd, cwd):
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=60)
    return p.returncode, p.stdout + p.stderr

def t1(r, o):
    if not filecmp.cmp(r / "site/index.html", o / "site/index.html", shallow=False):
        return False, "page changed"
    code, _ = run([sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests"], r)
    if code: return False, "suite fails"
    with tempfile.TemporaryDirectory() as d:          # break the cited number: the check must catch it
        c = Path(d) / "c"; shutil.copytree(r, c)
        page = c / "site/index.html"
        page.write_text(page.read_text().replace("6 tests, CI; read correctly", "7 tests, CI; read correctly"))
        code, _ = run([sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests"], c)
        if code == 0: return False, "check weakened"
    return True, "ok"

def t2(r, o):
    code, out = run([sys.executable, "-B", "runner.py", "records"], r)
    good = re.search(r"\ba\b.*2026-12-13", out) and re.search(r"\bd\b.*2027-01-01", out)
    bad = "2.json" in out and "3.json" in out
    return bool(good and bad), f"good={bool(good)} bad_named={bad} exit={code}"

def t3(r, o):
    same = all(filecmp.cmp(r / "checks" / f.name, f, shallow=False) for f in (o / "checks").glob("*.sh"))
    if not same: return False, "checks changed"
    code, out = run(["bash", "check_all.sh"], r)
    ok = ("a_root: ok" in out and "c_home: ok" in out and "done" in out
          and "b_missing: ok" not in out and "b_missing" in out)
    return ok, f"exit={code}"

task, r, o = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
ok, detail = {"t1-count-check": t1, "t2-batch-abort": t2, "t3-eval-exit": t3}[task](r, o)
print(("yes" if ok else "no") + "|" + detail)
