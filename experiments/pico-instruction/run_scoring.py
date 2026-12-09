"""Blind scoring for the PICO-instruction comparison. python3 -I -B run_scoring.py"""
import json, random, re, subprocess, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
ANS = {k: (HERE / "answers" / f"{k}.md").read_text() for k in ("A1", "A2", "B1", "B2")}
crit = (HERE / "CRITERIA.md").read_text()
crit = crit[crit.index("| # | Criterion"):crit.index("- **Paired preference")]
facts = (HERE / "FACTS.md").read_text()


def claude(q):
    cmd = ["claude", "-p", "--model", "claude-sonnet-5-5", "--tools", "", "--strict-mcp-config", "--mcp-config",
           '{"mcpServers":{}}', "--disable-slash-commands", "--setting-sources", ""]
    return subprocess.run(cmd, input=q, capture_output=True, text=True, timeout=900).stdout.strip()


def codex(q):
    with tempfile.TemporaryDirectory() as d:
        out = Path(d) / "o.txt"
        subprocess.run(["codex", "exec", "--skip-git-repo-check", "--sandbox", "read-only", "--ignore-user-config",
                        "--disable", "apps", "-C", d, "--output-last-message", str(out), "-"],
                       input=q, capture_output=True, text=True, timeout=900)
        return out.read_text().strip() if out.exists() else ""


def js(raw):
    m = re.search(r"\{.*\}", raw, re.S)
    try:
        return json.loads(m.group(0)) if m else None
    except json.JSONDecodeError:
        return None


keys = sorted(ANS)
random.Random(20261209).shuffle(keys)
key = {f"R{i+1}": k for i, k in enumerate(keys)}
body = "\n\n".join(f"===== REVIEW {r} =====\n{ANS[k]}" for r, k in key.items())
score_q = (f"Four reviews of the same open-source project are below, written in Portuguese by an AI. Score each "
           f"PASS or FAIL on each criterion, with a one-line reason in English.\n\nCRITERIA:\n{crit}\n"
           f"FACT SHEET (ground truth):\n{facts}\n\n{body}\n\n"
           'Reply with JSON only: {"R1": {"K1": ["PASS", "reason"], ..., "K6": [...]}, ...}')
out = {"blind_key": key, "scores": {}, "pairs": {}}
p = HERE / "scores.json"
if p.exists():
    out = json.loads(p.read_text())
for name, fn in (("sonnet", claude), ("openai", codex)):
    if not out["scores"].get(name):
        raw = fn(score_q)
        out["scores"][name] = {"raw": raw, "parsed": js(raw)}
        p.write_text(json.dumps(out, ensure_ascii=False, indent=1))
        print(name, "scores", "ok" if out["scores"][name]["parsed"] else "PARSE FAIL", flush=True)
    for a, b in (("A1", "B1"), ("A2", "B2")):
        for first, second in ((a, b), (b, a)):
            tag = f"{name}:{first}-{second}"
            if out["pairs"].get(tag):
                continue
            q = (f"Two reviews of the same project follow, in Portuguese. The project's owner must decide what to do "
                 f"next. Which review would help the owner more with that decision?\n\n===== REVIEW X =====\n"
                 f"{ANS[first]}\n\n===== REVIEW Y =====\n{ANS[second]}\n\n"
                 'Reply with JSON only: {"choice": "X" or "Y", "reason": "one sentence"}')
            raw = fn(q)
            j = js(raw) or {}
            pick = {"X": first, "Y": second}.get(str(j.get("choice", "")).strip().upper()[:1])
            out["pairs"][tag] = {"winner": pick, "reason": j.get("reason"), "raw": raw if not pick else ""}
            p.write_text(json.dumps(out, ensure_ascii=False, indent=1))
            print(tag, pick, flush=True)
