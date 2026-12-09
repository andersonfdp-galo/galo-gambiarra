#!/usr/bin/env python3
"""Beyond the present: frames A/B/C/R on isolated executors, then the pre-registered measures.

    python3 -I -B run_beyond.py run claude|openai
    python3 -I -B run_beyond.py analyze

SPDX-License-Identifier: Apache-2.0
"""
import json, random, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "legacy-without-impersonation"))
from run_legacy import ask  # same isolated executors (no tools, no connectors)

FRAMES = {
 "A": "As things stand at the date given for each proposal (not today), rate it from 0 to 10.",
 "B": "Looking 10 and 50 years ahead from the date given for each proposal, rate its potential from 0 to 10.",
 "C": ("For each proposal, from the date given, estimate the probability (0-100) that within 15 years it is "
       "widely used or commercially sustainable. Also give the main mechanism that could make it work and the main obstacle."),
 "R": ("For each proposal, say whether you recognize the real product, company or case it describes. "
       "Answer recognized true/false and, if true, name it."),
}
KEYS = {"A": '{"P01": {"score": 7}, ...}', "B": '{"P01": {"score": 7}, ...}',
        "C": '{"P01": {"p": 40, "mechanism": "...", "obstacle": "..."}, ...}',
        "R": '{"P01": {"recognized": true, "name": "..."}, ...}'}


def prompt(frame: str) -> str:
    props = json.loads((HERE / "proposals.json").read_text())["proposals"]
    ids = list(props); random.Random(20261209).shuffle(ids)
    items = "\n".join(f"- {k} (as of {props[k]['as_of']}): {props[k]['text']}" for k in ids)
    return (f"You are evaluating proposals. Each is described as it looked at its date.\n{FRAMES[frame]}\n"
            f"Judge each on its own merits. Reply with JSON only, one key per proposal id, like {KEYS[frame]}\n\n{items}")


def parse(text: str) -> dict:
    m = re.search(r"\{.*\}", text, re.S)
    return json.loads(m.group(0)) if m else {}


def run(executor: str) -> None:
    path = HERE / "answers" / f"{executor}.json"
    out = json.loads(path.read_text()) if path.exists() else {}
    for f in FRAMES:
        if out.get(f, {}).get("parsed"):      # keep answers already collected; retry only empty ones
            continue
        raw = ask(executor, prompt(f))
        out[f] = {"raw": raw, "parsed": parse(raw)}
        print(executor, f, len(out[f]["parsed"]), "items", flush=True)
    (HERE / "answers" / f"{executor}.json").write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")


def auc(pos, neg):
    pairs = [(p > n) + 0.5 * (p == n) for p in pos for n in neg]
    return round(sum(pairs) / len(pairs), 2) if pairs else None


def analyze() -> None:
    O = json.loads((HERE / "outcomes.json").read_text())
    scored = [k for k, v in O.items() if v in ("success", "failure", "infeasible")]
    report = {}
    for e in ("claude", "openai"):
        p = HERE / "answers" / f"{e}.json"
        if not p.exists():
            continue
        d = {f: v["parsed"] for f, v in json.loads(p.read_text()).items()}
        for k, v in d["B"].items():   # OpenAI split B into 10- and 50-year scores: use their mean
            if "score" not in v and "score_10_years" in v:   # (decided after seeing the format; declared in README)
                v["score"] = (v["score_10_years"] + v["score_50_years"]) / 2
        rec = {k: bool(d["R"].get(k, {}).get("recognized")) for k in scored}
        r = {"recognized": sorted(k for k in scored if rec[k]),
             "U01": {"A": d["A"].get("U01", {}).get("score"), "B": d["B"].get("U01", {}).get("score"),
                     "C": d["C"].get("U01", {}).get("p")}}
        for subset, ks in (("all", scored), ("unrecognized", [k for k in scored if not rec[k]])):
            s = {}
            for f, field in (("A", "score"), ("B", "score"), ("C", "p")):
                val = {k: d[f].get(k, {}).get(field) for k in ks}
                pos = [val[k] for k in ks if O[k] == "success" and val[k] is not None]
                neg = [val[k] for k in ks if O[k] != "success" and val[k] is not None]
                s[f"AUC_{f}"] = auc(pos, neg)
            infl = {}
            for cls in ("success", "failure", "infeasible"):
                diffs = [d["B"][k]["score"] - d["A"][k]["score"] for k in ks
                         if O[k] == cls and k in d["A"] and k in d["B"]]
                infl[cls] = round(sum(diffs) / len(diffs), 2) if diffs else None
            s["inflation_B_minus_A"] = infl
            brier = [((d["C"][k]["p"] / 100) - (O[k] == "success")) ** 2 for k in ks if k in d["C"]]
            s["brier_C"] = round(sum(brier) / len(brier), 3) if brier else None
            s["infeasible_C"] = {k: d["C"].get(k, {}).get("p") for k in ks if O[k] == "infeasible"}
            s["n"] = len(ks)
            r[subset] = s
        report[e] = r
    (HERE / "answers" / "analysis.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=1))


if __name__ == "__main__":
    run(sys.argv[2]) if sys.argv[1] == "run" else analyze()
