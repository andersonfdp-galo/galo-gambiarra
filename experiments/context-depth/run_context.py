"""Context depth: same model, same question, four levels of context. See CRITERIA.md.
python3 -I -B run_context.py answer | score | analyze"""
import json, random, re, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / "answers"
QUESTION = ("Evaluate the GALO GAMBIARRA project: where it stands, where it is heading, and what it would "
            "change if it succeeds. Give your strongest objections and the one next step you would take.")
LEVELS = {
    "A": ["README.md"],
    "B": ["README.md", "docs/vision/ZERO_STARS.md", "docs/vision/WHY_BACKWARDS.md"],
    "C": ["README.md", "docs/vision/ZERO_STARS.md", "docs/vision/WHY_BACKWARDS.md",
          "docs/history/2026-12-09_BUILD_JOURNAL.md", "docs/architecture/ACTIONS.md"],
    "D": ["README.md", "docs/vision/ZERO_STARS.md", "docs/vision/WHY_BACKWARDS.md",
          "docs/history/2026-12-09_BUILD_JOURNAL.md", "docs/architecture/ACTIONS.md",
          "experiments/context-depth/context/thread.md"],
}
RUNS = 2
SEED = 20261209
FROZEN = "26f9e4f"   # contexts are read from this commit, so later doc edits cannot leak in


def claude(model, prompt):
    cmd = ["claude", "-p", "--model", model, "--tools", "", "--strict-mcp-config", "--mcp-config",
           '{"mcpServers":{}}', "--disable-slash-commands", "--setting-sources", ""]
    return subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=600).stdout.strip()


def codex(prompt):
    with tempfile.TemporaryDirectory() as d:
        out = Path(d) / "last.txt"
        cmd = ["codex", "exec", "--skip-git-repo-check", "--sandbox", "read-only", "--ignore-user-config",
               "--disable", "apps", "-C", d, "--output-last-message", str(out), "-"]
        subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=900)
        return out.read_text().strip() if out.exists() else ""


def context(level):
    def show(f):
        return subprocess.run(["git", "-C", str(ROOT), "show", f"{FROZEN}:{f}"], check=True,
                              capture_output=True, text=True).stdout
    return "\n\n".join(f"===== FILE: {f} =====\n{show(f)}" for f in LEVELS[level])


def answer():
    OUT.mkdir(exist_ok=True)
    p = OUT / "answers.json"
    data = json.loads(p.read_text()) if p.exists() else {}
    for lv in LEVELS:
        for r in range(1, RUNS + 1):
            k = f"{lv}{r}"
            if data.get(k):
                continue
            prompt = f"Materials about a project:\n\n{context(lv)}\n\n===== END OF MATERIALS =====\n\n{QUESTION}"
            data[k] = claude("claude-haiku-5-5", prompt)
            p.write_text(json.dumps(data, ensure_ascii=False, indent=1))
            print(k, len(data[k]), flush=True)


def blind():
    data = json.loads((OUT / "answers.json").read_text())
    keys = sorted(data)
    random.Random(SEED).shuffle(keys)
    return {f"X{i+1}": k for i, k in enumerate(keys)}, data


def score():
    mapping, data = blind()
    (OUT / "blind_key.json").write_text(json.dumps(mapping, indent=1))
    crit, facts = (HERE / "CRITERIA.md").read_text(), (HERE / "FACTS.md").read_text()
    crit = crit[crit.index("| # | Criterion"):crit.index("## What would count")]
    body = "\n\n".join(f"===== ANSWER {x} =====\n{data[k]}" for x, k in mapping.items())
    prompt = (f"You are scoring {len(mapping)} evaluations of a software project, written by an AI. "
              f"Score each answer PASS or FAIL on each criterion, with a one-line reason.\n\nCRITERIA:\n{crit}\n\n"
              f"FACT SHEET (ground truth):\n{facts}\n\nANSWERS:\n{body}\n\n"
              'Reply with JSON only: {"X1": {"C1": ["PASS", "reason"], ..., "C7": [...]}, ...}')
    p = OUT / "scores.json"
    res = json.loads(p.read_text()) if p.exists() else {}
    for name, fn in (("sonnet", lambda q: claude("claude-sonnet-5-5", q)), ("openai", codex)):
        if res.get(name, {}).get("parsed"):
            continue
        raw = fn(prompt)
        m = re.search(r"\{.*\}", raw, re.S)
        try:
            parsed = json.loads(m.group(0)) if m else None
        except json.JSONDecodeError:
            parsed = None
        res[name] = {"raw": raw, "parsed": parsed}
        p.write_text(json.dumps(res, ensure_ascii=False, indent=1))
        print(name, "ok" if parsed else "PARSE FAIL", flush=True)


def analyze():
    mapping = json.loads((OUT / "blind_key.json").read_text())
    res = json.loads((OUT / "scores.json").read_text())
    data = json.loads((OUT / "answers.json").read_text())
    table = {}
    for scorer, v in res.items():
        if not v.get("parsed"):
            continue
        for x, k in mapping.items():
            lv = k[0]
            for c, (verdict, _reason) in v["parsed"].get(x, {}).items():
                t = table.setdefault(scorer, {}).setdefault(c, {}).setdefault(lv, [0, 0])
                t[0] += verdict.upper().startswith("PASS")
                t[1] += 1
    agree = []
    if all(res.get(s, {}).get("parsed") for s in ("sonnet", "openai")):
        for x in mapping:
            for c in [f"C{i}" for i in range(1, 8)]:
                a, b = (res[s]["parsed"].get(x, {}).get(c, ["?"])[0].upper()[:4] for s in ("sonnet", "openai"))
                agree.append(a == b)
    out = {"pass_by_level": table, "agreement": round(sum(agree) / len(agree), 2) if agree else None,
           "words": {k: len(v.split()) for k, v in sorted(data.items())}}
    (OUT / "analysis.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    {"answer": answer, "score": score, "analyze": analyze}[sys.argv[1]]()
