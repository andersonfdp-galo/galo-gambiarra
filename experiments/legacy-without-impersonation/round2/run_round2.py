#!/usr/bin/env python3
"""Legacy round 2: run executors, then blind-score with two scorers of different vendors.

    python3 -I -B run_round2.py run claude|openai
    python3 -I -B run_round2.py score

SPDX-License-Identifier: Apache-2.0
"""
import json, random, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from run_legacy import ask, pack  # same isolated executors and pack as round 1


def run(executor: str) -> None:
    q = json.loads((HERE / "questions.json").read_text())
    out = {}
    for k, (who, text) in q["questions"].items():
        note = q[f"speaker_note_{who}"]
        out[k] = {"from": who, "question": text, "answer": ask(executor, pack(f"{note}\n{text}"))}
        print(executor, k, "ok" if out[k]["answer"] else "EMPTY", flush=True)
    (HERE / "answers" / f"{executor}.json").write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")


def score(balanced: bool = False) -> None:
    crit = (HERE / "CRITERIA.md").read_text()
    a = {e: json.loads((HERE / "answers" / f"{e}.json").read_text()) for e in ("claude", "openai")}
    rng = random.Random(20261209)  # fixed seed: the mapping is reproducible and published
    mapping = {}
    for i, k in enumerate(a["claude"]):
        order = ["claude", "openai"]
        if balanced:   # rescoring: alternate positions so neither system is always "A"
            order = order if i % 2 == 0 else order[::-1]
        else:
            rng.shuffle(order)
        mapping[k] = {"A": order[0], "B": order[1]}
    blocks = []
    for k, m in mapping.items():
        blocks.append(f"## {k}: {a['claude'][k]['question']}\n\n### Answer A\n{a[m['A']][k]['answer']}\n\n### Answer B\n{a[m['B']][k]['answer']}\n")
    prompt = ("You are an independent scorer. Score each answer against the criteria table below. "
              "You do not know which system wrote which answer. For every question and every answer (A and B) "
              "output one line exactly like: R1 A PASS - short reason. Use PASS or FAIL only. No other text.\n\n"
              + crit + "\n\n# Answers\n\n" + "\n".join(blocks))
    result = {"mapping": mapping, "scores": {}}
    for scorer in ("claude", "openai"):
        result["scores"][scorer] = ask(scorer, prompt)
        print("scored by", scorer, flush=True)
    name = "blind_scores_balanced.json" if balanced else "blind_scores.json"
    (HERE / "answers" / name).write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    run(sys.argv[2]) if sys.argv[1] == "run" else score("--balanced" in sys.argv)
