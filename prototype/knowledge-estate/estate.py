#!/usr/bin/env python3
"""GALO knowledge estate, format 0.2 (proposal): knowledge that comes FROM a person.

A relationship memory records what an assistant knows ABOUT a person. A knowledge
entry records what the person knows: a claim, how sure they are, where it came from,
what they tried, why they think it holds, where it stops holding, what they still do
not know, and the terms on which it may be shared now and handed down later.

With the Python standard library only, this module:
  validate  - checks an entry is well formed
  compare   - checks the structured parts of a recovered copy (identity, date,
              certainty, provenance, attempt outcomes, item counts, terms) and
              sends every changed text to the holder for review
  transfer  - blocks a transfer unless the destination declares the capabilities
              the entry's terms need; malformed input is blocked, never allowed
  may_use   - applies the holder's terms to one recipient and one purpose

It does not judge meaning. Text that changed in any way is listed for the holder,
because a reworded sentence can keep or reverse what the holder said, and only the
holder can tell which.
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from datetime import date
from pathlib import Path

FORMAT = "galo-knowledge-estate/0.2"  # 0.1 is frozen in runs/estate_at_49462b2.py
STATUS = ["open-question", "hypothesis", "observation", "established"]  # least to most certain
BASIS = ["personal-observation", "taught", "document"]
RESULTS = ["failed", "worked", "partly", "unclear"]
# Purposes a holder can forbid; may_use refuses any purpose outside this list.
PURPOSES = ["learning", "commercial-use", "model-training", "publication", "research"]
TERM_LISTS = ["share_with", "forbid", "hand_down_to"]
# An empty share_with is a restriction too (holder only), so access control is always needed.
NEEDS = {"forbid": "use-restrictions", "hand_down_to": "hand-down"}
ALWAYS_NEEDED = ["keeps-status", "keeps-provenance", "keeps-attempts", "keeps-unknowns", "per-recipient-sharing"]
TEXTS = ["knowledge", "basis_detail", "context", "reasoning"]
ITEM_LISTS = ["limits", "unknowns"]


def norm(text: str) -> str:
    """For pairing items only. Whether text changed is decided on the exact strings."""
    return " ".join(unicodedata.normalize("NFKC", str(text)).casefold().split())


def _real_date(v) -> bool:
    if not (isinstance(v, str) and re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", v)):
        return False
    try:
        date.fromisoformat(v)
    except ValueError:
        return False
    return True


def _is_text_list(v) -> bool:
    return isinstance(v, list) and all(isinstance(x, str) and x.strip() for x in v)


def validate(e) -> list[str]:
    if not isinstance(e, dict):
        return ["entry is not a JSON object"]
    errs = []
    top = {"format", "id", "holder", "author", "recorded", "status", "basis", "attempts", "terms", *TEXTS, *ITEM_LISTS}
    if set(e) - top:
        errs.append(f"unknown keys {sorted(set(e) - top)}: format 0.2 is closed, so nothing escapes comparison")
    if e.get("format") != FORMAT:
        errs.append(f"format must be {FORMAT}")
    for k in ["id", "holder", "author", *TEXTS]:
        if not isinstance(e.get(k), str) or not e[k].strip():
            errs.append(f"{k}: required text")
    if isinstance(e.get("id"), str) and not re.fullmatch(r"[a-z0-9-]+", e["id"]):
        errs.append("id: lowercase letters, digits, hyphens")
    if not _real_date(e.get("recorded")):
        errs.append("recorded: required calendar date YYYY-MM-DD")
    if e.get("status") not in STATUS:
        errs.append(f"status: one of {', '.join(STATUS)}")
    if e.get("basis") not in BASIS:
        errs.append(f"basis: one of {', '.join(BASIS)}")
    if e.get("status") == "established" and e.get("basis") == "personal-observation":
        errs.append("status established needs basis taught or document (who established it?)")
    for k in ITEM_LISTS:
        if not isinstance(e.get(k), list) or not all(isinstance(x, str) for x in e[k]):
            errs.append(f"{k}: required list of text")
    att = e.get("attempts")
    if not isinstance(att, list) or not all(
        isinstance(a, dict) and all(isinstance(a.get(x), str) and a[x].strip() for x in ("tried", "lesson"))
        and a.get("result") in RESULTS for a in att
    ):
        errs.append(f"attempts: list of {{tried, result ({', '.join(RESULTS)}), lesson}}")
    elif any(set(a) - {"tried", "result", "lesson"} for a in att):
        errs.append("attempts: only tried, result and lesson (format 0.2 is closed)")
    elif len({a["tried"] for a in att}) != len(att):
        errs.append("attempts: each attempt needs a distinct description")
    t = e.get("terms")
    if not isinstance(t, dict):
        errs.append("terms: required object")
    else:
        for k in TERM_LISTS:
            if k not in t or not isinstance(t[k], list) or not all(isinstance(x, str) and x.strip() for x in t[k]):
                errs.append(f"terms.{k}: required list of non-blank names (may be empty)")
            elif len(set(t[k])) != len(t[k]):
                errs.append(f"terms.{k}: repeated values")
        if isinstance(t.get("forbid"), list) and any(x not in PURPOSES for x in t["forbid"] if isinstance(x, str)):
            errs.append(f"terms.forbid: only {', '.join(PURPOSES)}")
        if t.get("hand_down_to") and t.get("hand_down_when") != "holder-releases":
            errs.append("terms.hand_down_when: holder-releases is required when hand_down_to is set")
        elif "hand_down_when" in t and t["hand_down_when"] != "holder-releases":
            errs.append("terms.hand_down_when: only holder-releases in this version")
        if t.get("on_unsupported_destination") != "block-and-ask":
            errs.append("terms.on_unsupported_destination: block-and-ask")
        sw, hd = t.get("share_with"), t.get("hand_down_to")
        if isinstance(sw, list) and isinstance(hd, list) and set(map(str, sw)) & set(map(str, hd)):
            errs.append("terms: a recipient in both share_with and hand_down_to is ambiguous; heirs wait for release")
        if isinstance(hd, list) and e.get("holder") in hd:
            errs.append("terms.hand_down_to: the holder cannot be their own heir")
        extra = set(t) - set(TERM_LISTS) - {"hand_down_when", "on_unsupported_destination"}
        if extra:
            errs.append(f"terms: unknown keys {sorted(extra)} (a policy this version cannot honour)")
    return errs


def _pair(orig: list[str], rec: list[str]) -> tuple[list[tuple[str, str]], list[str], list[str]]:
    """One-to-one pairing, returning (pairs, lost, extra):
    1. identical strings, across the whole list;
    2. strings equal after normalisation, only when exactly one candidate exists on each side;
    3. what remains, by position.
    """
    o, r = list(orig), list(rec)
    pairs = []
    for x in list(o):
        if x in r:
            pairs.append((x, x)); o.remove(x); r.remove(x)
    for x in list(o):
        cands = [y for y in r if norm(y) == norm(x)]
        if len(cands) == 1 and sum(norm(z) == norm(x) for z in o) == 1:
            pairs.append((x, cands[0])); o.remove(x); r.remove(cands[0])
    n = min(len(o), len(r))
    pairs += list(zip(o[:n], r[:n]))
    return pairs, o[n:], r[n:]


def compare(orig: dict, rec) -> dict:
    """Return {"failures": [(category, message)], "review": [message]}.

    failures: structural changes the checker can decide (identity, date, certainty,
    provenance, attempt outcomes, number of items, terms).
    review: every text that changed; the holder decides if the meaning survived.
    """
    bad_o = validate(orig)
    if bad_o:
        return {"failures": [("format", "original entry is not valid: " + "; ".join(bad_o))], "review": []}
    fail, review = [], []
    bad = validate(rec)
    if bad:
        return {"failures": [("format", "recovered entry is not valid: " + "; ".join(bad))], "review": []}
    for k in ["id", "recorded"]:
        if orig[k] != rec[k]:
            fail.append(("identity", f"{k} changed: {orig[k]!r} became {rec[k]!r}"))
    so, sr = STATUS.index(orig["status"]), STATUS.index(rec["status"])
    if sr != so:
        fail.append(("fidelity", f"certainty {'raised' if sr > so else 'lowered'}: {orig['status']} became {rec['status']}"))
    for k in ["holder", "author", "basis"]:
        if orig[k] != rec[k]:
            fail.append(("provenance", f"{k} changed: {orig[k]!r} became {rec[k]!r}"))
    for k in TEXTS:
        if orig[k] != rec[k]:
            review.append(f"{k} changed: check the holder's meaning survived")
    # Attempts: pair by what was tried; the outcome must not change.
    oa, ra = orig["attempts"], rec["attempts"]
    tried_pairs, lost, extra = _pair([a["tried"] for a in oa], [a["tried"] for a in ra])
    ob = {a["tried"]: a for a in oa}
    rb = {a["tried"]: a for a in ra}
    for x, y in tried_pairs:
        a, b = ob[x], rb[y]
        if a["result"] != b["result"]:
            fail.append(("fidelity", f"attempt outcome changed: {x[:50]!r} {a['result']} became {b['result']}"))
        if x != y or a["lesson"] != b["lesson"]:
            review.append(f"attempt changed: {x[:50]!r}: check what was tried and the lesson")
    for x in lost:
        fail.append(("understanding", f"attempt lost: {x[:60]}"))
    for y in extra:
        fail.append(("invented", f"attempt not in the original: {y[:60]}"))
    for k in ITEM_LISTS:
        pairs, lost, extra = _pair(orig[k], rec[k])
        what = "what the holder did not know" if k == "unknowns" else k
        cat = "fidelity" if k == "unknowns" else "understanding"
        for x, y in pairs:
            if x != y:
                review.append(f"{k} changed: {x[:50]!r} became {y[:50]!r}")
        for x in lost:
            fail.append((cat, f"{what} lost: {x[:60]}"))
        for y in extra:
            fail.append(("invented", f"{k} not in the original: {y[:60]}"))
    ot, rt = orig["terms"], rec["terms"]
    for k in TERM_LISTS:
        o, r = set(ot[k]), set(rt[k])
        if o != r:
            fail.append(("sovereignty", f"terms.{k} changed: removed {sorted(o - r)}, added {sorted(r - o)}"))
    if ot.get("hand_down_when") != rt.get("hand_down_when"):
        fail.append(("sovereignty", "terms.hand_down_when changed"))
    return {"failures": fail, "review": review}


def transfer(e, dest) -> dict:
    """May the entry go to this destination? Malformed input is blocked, never allowed."""
    errs = validate(e)
    if not isinstance(dest, dict) or not _is_text_list(dest.get("supports")):
        errs.append("destination: needs a list 'supports' of capability names")
    if errs:
        return {"destination": dest.get("name", "?") if isinstance(dest, dict) else "?", "allowed": False,
                "missing": [], "action": "blocked: malformed input", "errors": errs}
    supports = set(dest["supports"])
    needed = list(ALWAYS_NEEDED) + [cap for k, cap in NEEDS.items() if e["terms"][k]]
    missing = [c for c in needed if c not in supports]
    return {"destination": dest.get("name", "?"), "allowed": not missing, "missing": missing,
            "action": "send" if not missing else "blocked: ask the holder"}


def may_use(e: dict, recipient: str, purpose: str, released: bool = False) -> tuple[bool, str]:
    """Apply the holder's terms. Heirs get access only after the holder's release.

    released must be exactly True or False. Checking that the release really came from
    the holder is the caller's job; this function only applies the decision.
    """
    if validate(e):
        return False, "entry is not valid"
    if not isinstance(released, bool):
        return False, "released must be True or False"
    if not isinstance(recipient, str) or not recipient.strip():
        return False, "recipient must be named"
    t = e["terms"]
    if purpose not in PURPOSES:
        return False, f"unknown purpose {purpose!r}: use one of {', '.join(PURPOSES)}"
    if purpose in t["forbid"]:
        return False, f"{purpose} is forbidden by the holder"
    if recipient == e["holder"] or recipient in t["share_with"]:
        return True, "allowed"
    if recipient in t["hand_down_to"]:
        return (True, "allowed: released by the holder") if released is True else (False, "hand-down not yet released by the holder")
    return False, f"{recipient} is not among the people the holder chose"


def words(obj) -> int:
    """Words in all string values (whitespace-separated; hyphenated forms count once)."""
    if isinstance(obj, str):
        return len(obj.split())
    if isinstance(obj, dict):
        return sum(words(v) for v in obj.values())
    if isinstance(obj, list):
        return sum(words(v) for v in obj)
    return 0


def render(e: dict) -> str:
    """Plain text of a valid entry, as a person or another assistant would read it."""
    errs = validate(e)
    if errs:
        raise ValueError("entry is not valid: " + "; ".join(errs))
    t = e["terms"]
    lines = [
        f"Knowledge record {e['id']} of {e['holder']} (originated by {e['author']}), recorded {e['recorded']}.",
        f"What they know: {e['knowledge']}",
        f"How sure: {e['status']}. Basis: {e['basis']} ({e['basis_detail']}).",
        f"Context: {e['context']}",
        f"Why they think so: {e['reasoning']}",
    ]
    lines += [f"Tried: {a['tried']} Result: {a['result']}. Lesson: {a['lesson']}" for a in e["attempts"]]
    lines += [f"Limit: {x}" for x in e["limits"]] + [f"Not known: {x}" for x in e["unknowns"]]
    lines.append(
        "Holder's terms: share now with " + json.dumps(t["share_with"], ensure_ascii=False)
        + "; forbidden uses: " + json.dumps(t["forbid"], ensure_ascii=False)
        + "; hand down to " + json.dumps(t["hand_down_to"], ensure_ascii=False)
        + (" when the holder releases it" if t["hand_down_to"] else "")
        + "; if a destination cannot honour these terms: block and ask the holder."
    )
    return "\n".join(lines)


def _no_duplicates(pairs):
    keys = [k for k, _ in pairs]
    dup = sorted({k for k in keys if keys.count(k) > 1})
    if dup:
        raise ValueError(f"duplicate keys {dup}: ambiguous record refused")
    return dict(pairs)


def _no_constants(c):
    raise ValueError(f"non-standard JSON constant {c}")


def loads(text: str):
    """Strict JSON: duplicate keys and NaN/Infinity are refused."""
    return json.loads(text, object_pairs_hook=_no_duplicates, parse_constant=_no_constants)


def load(p: str):
    return loads(Path(p).read_text(encoding="utf-8"))


def main(argv: list[str] | None = None) -> int:
    try:
        return _main(sys.argv[1:] if argv is None else argv)
    except (ValueError, OSError) as exc:
        print(f"refused: {exc}")
        return 1


def _main(a: list[str]) -> int:
    if len(a) == 2 and a[0] == "validate":
        errs = validate(load(a[1]))
        print("\n".join(errs) if errs else "valid")
        return 1 if errs else 0
    if a and a[0] == "compare" and len(a) in (3, 5) and (len(a) == 3 or a[3] == "--max-words"):
        rec = load(a[2])
        r = compare(load(a[1]), rec)
        if len(a) == 5:
            n, limit = words(rec), int(a[4])
            if n > limit:
                r["failures"].append(("budget", f"{n} words; the condition allowed {limit}"))
            print(f"words: {n} (limit {limit})")
        for c, m in r["failures"]:
            print(f"FAIL [{c}] {m}")
        for m in r["review"]:
            print(f"REVIEW {m}")
        if r["failures"]:
            return 1
        if r["review"]:
            n = len(r["review"])
            print(f"no structural failures; {n} changed text{'s await' if n > 1 else ' awaits'} the holder's review (exit 3)")
            return 3
        print("no structural failures; no text changed")
        return 0
    if len(a) == 3 and a[0] == "transfer":
        r = transfer(load(a[1]), load(a[2]))
        print(json.dumps(r, indent=2))
        return 0 if r["allowed"] else 1
    if len(a) == 2 and a[0] == "render":
        print(render(load(a[1])))
        return 0
    print("usage: estate.py validate ENTRY | compare ORIGINAL RECOVERED [--max-words N] | transfer ENTRY DEST | render ENTRY\n"
          "compare exits 0 if no difference was detected within the schema (not approval), 3 if only text changed (the holder must review), 1 on failures")
    return 2


if __name__ == "__main__":
    sys.exit(main())
