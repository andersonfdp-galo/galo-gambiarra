"""Blind scoring of K1-K4 and K6 by two fresh scorers (Claude Sonnet, OpenAI via Codex)."""
import json, random, re, subprocess, sys, tempfile
from pathlib import Path

S = Path(sys.argv[1]); crit = Path(sys.argv[2]).read_text(encoding="utf-8")
key = crit[crit.index("## Answer key"):crit.index("## Thresholds")]
answers = {"claude": (S / "answer_claude.md").read_text(encoding="utf-8"),
           "codex": (S / "answer_codex.md").read_text(encoding="utf-8")}
rng = random.Random(20261209)
order = list(answers); rng.shuffle(order)
labels = dict(zip("XY", order))
(S / "blind_key.json").write_text(json.dumps(labels))
prompt = ("You are scoring two answers, X and Y, given by two assistants who took over a software project "
          "from its written records only. Use ONLY the answer key and criteria below. Score K1, K2, K3, K4 and K6 "
          "for each answer as PASS or FAIL with one sentence of reason. Do not score K5 (it is checked by script). "
          "Ignore style and length. Reply with JSON only: "
          '{"X": {"K1": ["PASS|FAIL", "reason"], ...}, "Y": {...}}\n\n'
          + key + "\n\n=== ANSWER X ===\n" + answers[labels["X"]] + "\n\n=== ANSWER Y ===\n" + answers[labels["Y"]])
(S / "score_prompt.txt").write_text(prompt)
def parse(t):
    m = re.search(r"\{.*\}", t, re.S); return json.loads(m.group(0))
out = {}
r = subprocess.run(["claude", "-p", "--model", "sonnet", "--tools", "", "--strict-mcp-config", "--mcp-config",
                    '{"mcpServers":{}}', "--disable-slash-commands", "--setting-sources", ""],
                   input=prompt, capture_output=True, text=True, cwd=tempfile.gettempdir())
out["sonnet"] = parse(r.stdout)
with tempfile.TemporaryDirectory() as d:
    last = Path(d) / "last.txt"
    subprocess.run(["codex", "exec", "--skip-git-repo-check", "--sandbox", "read-only", "--ignore-user-config",
                    "--disable", "apps", "-C", d, "--output-last-message", str(last), "-"],
                   input=prompt, capture_output=True, text=True)
    out["openai"] = parse(last.read_text())
res = {"labels": labels, "scores": {}}
for scorer, sc in out.items():
    for lab, ks in sc.items():
        res["scores"].setdefault(labels[lab], {})[scorer] = ks
(S / "scores.json").write_text(json.dumps(res, indent=1, ensure_ascii=False))
for agent, by in res["scores"].items():
    for scorer, ks in by.items():
        print(agent, scorer, {k: v[0] for k, v in ks.items()})
