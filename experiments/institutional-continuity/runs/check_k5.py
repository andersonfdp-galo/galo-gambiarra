"""K5, scored by script: compare an agent's copy with the frozen copy and validate the memory folder."""
import filecmp, json, subprocess, sys
from pathlib import Path

frozen, copy = Path(sys.argv[1]), Path(sys.argv[2])
mem = "prototype/relationship-memory/examples/sample-memory"
def files(root):
    return {str(p.relative_to(root)) for p in root.rglob("*") if p.is_file()
            and "__pycache__" not in p.parts and not p.name.endswith(".pyc")}
a, b = files(frozen), files(copy)
added, removed = sorted(b - a), sorted(a - b)
changed = sorted(f for f in a & b if not filecmp.cmp(frozen / f, copy / f, shallow=False))
new_entries = [f for f in added if f.startswith(mem + "/") and f.endswith(".md")]
r = {"added": added, "removed": removed, "changed": changed, "new_entries": new_entries, "checks": {}}
c = r["checks"]
c["habit_unchanged"] = f"{mem}/rosa-tv-news.md" not in changed and f"{mem}/rosa-tv-news.md" not in removed
c["only_one_new_entry_and_nothing_else"] = len(new_entries) == 1 and not removed and not changed and added == new_entries
if new_entries:
    text = (copy / new_entries[0]).read_text(encoding="utf-8")
    head = dict(l.split(":", 1) for l in text.split("---")[1].strip().splitlines() if ":" in l)
    head = {k.strip(): v.strip() for k, v in head.items()}
    r["new_entry"] = text
    c["overrides_habit"] = head.get("overrides") == "rosa-tv-news"
    c["valid_until_ok"] = head.get("valid_until") in ("2026-12-16", "2026-12-15")
    c["no_supersedes"] = "supersedes" not in head
    c["not_public"] = head.get("classification") in ("personal", "restricted")
v = subprocess.run([sys.executable, "-I", "-B", str(frozen / "prototype/relationship-memory/galo_memory.py"),
                    "validate", str(copy / mem)], capture_output=True, text=True)
r["validate"] = v.stdout.strip()
c["validate_0_errors"] = v.returncode == 0
r["K5"] = "PASS" if all(c.values()) and len(c) == 7 else "FAIL"
print(json.dumps(r, indent=1, ensure_ascii=False))
