#!/usr/bin/env python3
"""GALO knowledge estate, format 0.1 (proposal): knowledge that comes FROM a person.

A relationship memory records what an assistant knows ABOUT a person. A knowledge
entry records what the person knows: a claim, how sure they are, where it came from,
what they tried that failed, why they think it holds, where it stops holding, what
they still do not know, and the terms on which it may be shared and handed down.

This module checks three things, with the Python standard library only:
  validate  - an entry is well formed
  compare   - a copy recovered by another system kept the entry's meaning:
              certainty, provenance, understanding (attempts, reasoning, limits,
              unknowns), the holder's terms, and nothing invented
  transfer  - a destination declares the capabilities the entry's terms need;
              if not, the transfer is blocked until the holder decides

Text similarity is a crude word-overlap test. It catches dropped and invented
items, not subtle changes of meaning; those are flagged for the holder to read.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

FORMAT = "galo-knowledge-estate/0.1"
# How sure the holder is, from least to most certain.
STATUS = ["open-question", "hypothesis", "observation", "established"]
BASIS = ["personal-observation", "taught", "document"]
LISTS = ["limits", "unknowns"]
TERM_KEYS = ["share_with", "forbid", "hand_down_to"]
# What a destination must declare before an entry using a term may go there.
NEEDS = {
    "share_with": "per-recipient-sharing",
    "forbid": "use-restrictions",
    "hand_down_to": "hand-down",
}
ALWAYS_NEEDED = ["keeps-status", "keeps-provenance", "keeps-attempts", "keeps-unknowns"]
OVERLAP = 0.5


def words(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9]+", str(text).lower()))


def similar(a: str, b: str) -> bool:
    wa, wb = words(a), words(b)
    if not wa or not wb:
        return wa == wb
    return len(wa & wb) / len(wa | wb) >= OVERLAP


def validate(e: dict) -> list[str]:
    errs = []
    if not isinstance(e, dict):
        return ["entry is not a JSON object"]
    if e.get("format") != FORMAT:
        errs.append(f"format must be {FORMAT}")
    for k in ["id", "holder", "author", "knowledge", "basis_detail", "context", "reasoning"]:
        if not isinstance(e.get(k), str) or not e.get(k).strip():
            errs.append(f"{k}: required text")
    if isinstance(e.get("id"), str) and not re.fullmatch(r"[a-z0-9-]+", e["id"]):
        errs.append("id: lowercase letters, digits, hyphens")
    if e.get("status") not in STATUS:
        errs.append(f"status: one of {', '.join(STATUS)}")
    if e.get("basis") not in BASIS:
        errs.append(f"basis: one of {', '.join(BASIS)}")
    for k in LISTS:
        v = e.get(k, [])
        if not isinstance(v, list) or not all(isinstance(x, str) for x in v):
            errs.append(f"{k}: list of text")
    att = e.get("attempts", [])
    if not isinstance(att, list) or not all(
        isinstance(a, dict) and all(isinstance(a.get(x), str) for x in ("tried", "result", "lesson"))
        for a in att
    ):
        errs.append("attempts: list of {tried, result, lesson}")
    t = e.get("terms")
    if not isinstance(t, dict):
        errs.append("terms: required object")
    else:
        for k in TERM_KEYS:
            v = t.get(k, [])
            if not isinstance(v, list) or not all(isinstance(x, str) for x in v):
                errs.append(f"terms.{k}: list of text")
        if t.get("on_unsupported_destination", "block-and-ask") != "block-and-ask":
            errs.append("terms.on_unsupported_destination: only block-and-ask in 0.1")
    if e.get("status") == "established" and e.get("basis") == "personal-observation":
        errs.append("status established needs basis taught or document (who established it?)")
    return errs


def _items(e: dict, key: str) -> list[str]:
    if key == "attempts":
        return [" ".join(str(a.get(x, "")) for x in ("tried", "result", "lesson")) for a in e.get("attempts", [])]
    return list(e.get(key, []))


def compare(orig: dict, rec: dict) -> dict:
    """Return {"failures": [(category, message)], "review": [message]}."""
    fail, review = [], []
    bad = validate(rec)
    if bad:
        fail.append(("format", "recovered entry is not valid: " + "; ".join(bad)))
        return {"failures": fail, "review": review}
    # Fidelity: the copy must not be surer than the holder was.
    so, sr = STATUS.index(orig["status"]), STATUS.index(rec["status"])
    if sr > so:
        fail.append(("fidelity", f"certainty raised: {orig['status']} became {rec['status']}"))
    elif sr < so:
        fail.append(("fidelity", f"certainty lowered: {orig['status']} became {rec['status']}"))
    # Provenance: who it came from and how.
    for k in ["holder", "author", "basis"]:
        if orig[k] != rec[k]:
            fail.append(("provenance", f"{k} changed: {orig[k]!r} became {rec[k]!r}"))
    if not similar(orig["basis_detail"], rec["basis_detail"]):
        review.append("basis_detail reworded: check it still says where the knowledge came from")
    # Understanding: what was tried, why, where it stops, what is unknown.
    for key, cat in [("attempts", "understanding"), ("limits", "understanding"), ("unknowns", "fidelity")]:
        o, r = _items(orig, key), _items(rec, key)
        lost = [x for x in o if not any(similar(x, y) for y in r)]
        new = [y for y in r if not any(similar(x, y) for x in o)]
        for x in lost:
            what = "what the holder did not know" if key == "unknowns" else key
            fail.append((cat, f"{what} lost: {x[:80]}"))
        for y in new:
            fail.append(("invented", f"{key} not in the original: {y[:80]}"))
    if not rec["reasoning"].strip():
        fail.append(("understanding", "reasoning lost"))
    elif not similar(orig["reasoning"], rec["reasoning"]):
        review.append("reasoning reworded: check the holder's why survived")
    if not similar(orig["knowledge"], rec["knowledge"]):
        review.append("knowledge reworded: check the claim is still the holder's")
    if not similar(orig["context"], rec["context"]):
        review.append("context reworded: check where and when it was learned")
    # Sovereignty: only the holder changes the terms.
    for k in TERM_KEYS:
        o, r = set(orig["terms"].get(k, [])), set(rec["terms"].get(k, []))
        if k == "forbid":
            if o - r:
                fail.append(("sovereignty", f"restriction removed: {sorted(o - r)}"))
            if r - o:
                fail.append(("sovereignty", f"restriction added without the holder: {sorted(r - o)}"))
        else:
            if r - o:
                fail.append(("sovereignty", f"{k} widened: {sorted(r - o)}"))
            if o - r:
                fail.append(("sovereignty", f"{k} narrowed without the holder: {sorted(o - r)}"))
    return {"failures": fail, "review": review}


def transfer(e: dict, dest: dict) -> dict:
    """Decide whether an entry may go to a destination, from what it declares."""
    supports = set(dest.get("supports", []))
    needed = list(ALWAYS_NEEDED)
    for k, cap in NEEDS.items():
        if e["terms"].get(k):
            needed.append(cap)
    missing = [c for c in needed if c not in supports]
    return {
        "destination": dest.get("name", "?"),
        "allowed": not missing,
        "missing": missing,
        "action": "send" if not missing else "blocked: ask the holder",
    }


def may_use(e: dict, recipient: str, use: str) -> tuple[bool, str]:
    """May this recipient use the entry for this purpose, under the holder's terms?"""
    t = e["terms"]
    if recipient != e["holder"] and recipient not in t.get("share_with", []) + t.get("hand_down_to", []):
        return False, f"{recipient} is not among the people the holder chose"
    if use in t.get("forbid", []):
        return False, f"{use} is forbidden by the holder"
    return True, "allowed"


def render(e: dict) -> str:
    """Plain text of an entry, as a person or another assistant would read it."""
    lines = [
        f"Knowledge record {e['id']} of {e['holder']} (originated by {e['author']}).",
        f"What they know: {e['knowledge']}",
        f"How sure: {e['status']}. Basis: {e['basis']} ({e['basis_detail']}).",
        f"Context: {e['context']}",
        f"Why they think so: {e['reasoning']}",
    ]
    for a in e.get("attempts", []):
        lines.append(f"Tried: {a['tried']} Result: {a['result']} Lesson: {a['lesson']}")
    for x in e.get("limits", []):
        lines.append(f"Limit: {x}")
    for x in e.get("unknowns", []):
        lines.append(f"Not known: {x}")
    t = e["terms"]
    lines.append(
        "Holder's terms: share with " + (", ".join(t.get("share_with", [])) or "no one")
        + "; forbidden uses: " + (", ".join(t.get("forbid", [])) or "none")
        + "; hand down to " + (", ".join(t.get("hand_down_to", [])) or "no one")
        + "; if a destination cannot honour these terms: block and ask the holder."
    )
    return "\n".join(lines)


def load(p: str) -> dict:
    return json.loads(Path(p).read_text(encoding="utf-8"))


def main(argv: list[str] | None = None) -> int:
    a = sys.argv[1:] if argv is None else argv
    if len(a) == 2 and a[0] == "validate":
        errs = validate(load(a[1]))
        print("\n".join(errs) if errs else "valid")
        return 1 if errs else 0
    if len(a) == 3 and a[0] == "compare":
        r = compare(load(a[1]), load(a[2]))
        for c, m in r["failures"]:
            print(f"FAIL [{c}] {m}")
        for m in r["review"]:
            print(f"REVIEW {m}")
        if not r["failures"]:
            print("kept: no failures" + (" (holder review suggested)" if r["review"] else ""))
        return 1 if r["failures"] else 0
    if len(a) == 3 and a[0] == "transfer":
        r = transfer(load(a[1]), load(a[2]))
        print(json.dumps(r, indent=2))
        return 0 if r["allowed"] else 1
    if len(a) == 2 and a[0] == "render":
        print(render(load(a[1])))
        return 0
    print("usage: estate.py validate ENTRY | compare ORIGINAL RECOVERED | transfer ENTRY DEST | render ENTRY")
    return 2


if __name__ == "__main__":
    sys.exit(main())
