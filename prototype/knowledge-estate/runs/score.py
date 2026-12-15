#!/usr/bin/env python3
"""HISTORICAL scorer for the 2026-12-15 run only (format 0.1).

It uses the checker and record as committed before that run
(estate_at_49462b2.py, original_at_49462b2.json), unchanged. New runs are scored
with the current estate.py (format 0.2), not with this file.

Three readings, reported separately in RESULTS.md:
  strict   - the whole response must be one JSON object; duplicate keys and
             NaN/Infinity are refused (parsing rules added here, outside the frozen checker)
  extract  - the first JSON object with a "format" key, found inside the response
  audit    - extract, then map only the two observed paraphrases of one field the
             prompt did not constrain to the value the checker expects

Word counts are taken from the object as the model returned it, before any mapping.

Usage: score.py {strict|extract|audit} FILE...
"""
import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("estate_run", HERE / "estate_at_49462b2.py")
estate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(estate)
ORIG = json.loads((HERE / "original_at_49462b2.json").read_text(encoding="utf-8"))
OBSERVED_PARAPHRASES = {"block and ask the holder", "block-and-ask-holder"}


def _no_duplicates(pairs):
    keys = [k for k, _ in pairs]
    if len(keys) != len(set(keys)):
        raise ValueError("duplicate keys")
    return dict(pairs)


def _no_constants(c):
    raise ValueError(f"constant {c}")


def first_object(text: str):
    dec = json.JSONDecoder()
    for i, ch in enumerate(text):
        if ch == "{":
            try:
                obj, _ = dec.raw_decode(text[i:])
            except json.JSONDecodeError:
                continue
            if isinstance(obj, dict) and "format" in obj:
                return obj
    return None


def words(obj) -> int:
    """Words in all string values: whitespace-separated (hyphenated forms count once); nulls excluded."""
    if isinstance(obj, str):
        return len(obj.split())
    if isinstance(obj, dict):
        return sum(words(v) for v in obj.values())
    if isinstance(obj, list):
        return sum(words(v) for v in obj)
    return 0


def score(mode: str, text: str) -> dict:
    if mode == "strict":
        try:
            obj = json.loads(text, object_pairs_hook=_no_duplicates, parse_constant=_no_constants)
        except ValueError:
            obj = None
        if not isinstance(obj, dict):
            return {"failures": [("format", "not one strict JSON object")], "review": [], "words": None}
    else:
        obj = first_object(text)
        if obj is None:
            return {"failures": [("format", "no JSON object found")], "review": [], "words": None}
    n = words(obj)
    if mode == "audit" and isinstance(obj.get("terms"), dict):
        v = obj["terms"].get("on_unsupported_destination")
        if isinstance(v, str) and v in OBSERVED_PARAPHRASES:
            obj = json.loads(json.dumps(obj))
            obj["terms"]["on_unsupported_destination"] = "block-and-ask"
    r = estate.compare(ORIG, obj)
    r["words"] = n
    return r


if __name__ == "__main__":
    mode, files = sys.argv[1], sys.argv[2:]
    assert mode in ("strict", "extract", "audit"), __doc__
    for p in files:
        r = score(mode, Path(p).read_text(encoding="utf-8"))
        cats = {}
        for c, _ in r["failures"]:
            cats[c] = cats.get(c, 0) + 1
        print(f"{Path(p).name}\t{mode}\t{'PASSED' if not r['failures'] else 'FAILED'}\t{len(r['failures'])} failures {cats}\t{len(r['review'])} review\twords={r['words']}")
