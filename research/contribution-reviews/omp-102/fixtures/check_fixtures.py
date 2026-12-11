"""Fixture checker for cases.json (OMP #102 / #108).

Scope: a single-origin dataset with normalized UTC timestamps (compared as
strings) and only the revision links shown in the cases. It does not use
`ancestors`, cross-memory `supersedes`, historical reads or exports, so it
is not a SPEC v0.6.1 conformance reader. A current read at instant t
(SPEC 3.3.1, 3.3.3, with #108's proposed current-read filter and valid_at
predicate):
  - keep only head revisions (drop a rev that a present revision of the
    same identifier supersedes);
  - keep a memory when valid_from <= t < valid_until (a missing bound is
    open);
  - encodings starting with C: a valid memory with a temporarily_overrides link hides
    its target identifier (any revision) while it is valid. An exception
    with no valid_until must carry hold: awaiting-approval, never omit it.
Optional: as_of (ignore revisions written later), scopes (keep memories
sharing a scope), filter order for scopes and overrides.

Run: python check_fixtures.py  (exit 0 when every expected read matches)
"""
import json
import sys
from pathlib import Path

OVERRIDE = "temporarily_overrides"


def written_at(m):
    return m.get("updated_at") or m["created_at"]


def heads(memories, as_of=None):
    present = [m for m in memories if as_of is None or written_at(m) <= as_of]
    superseded = set()
    for m in present:
        for link in m.get("links", []):
            if link.get("rel") == "supersedes" and link.get("target") == m["identifier"] and link.get("rev"):
                superseded.add((m["identifier"], link["rev"]))
    return [m for m in present if (m["identifier"], m["rev"]) not in superseded]


def valid_at(m, t):
    return m.get("valid_from", "") <= t and (m.get("valid_until") is None or t < m["valid_until"])


def in_scope(m, scopes):
    return scopes is None or not m.get("scope") or bool(set(m["scope"]) & set(scopes))


def apply_overrides(ms):
    hidden = set()
    for m in ms:
        for link in m.get("links", []):
            if link.get("rel") == OVERRIDE:
                if m.get("valid_until") is None and m.get("hold") != "awaiting-approval":
                    raise ValueError(f"{m['identifier']}: open-ended exception without hold")
                hidden.add(link["target"])
    return [m for m in ms if m["identifier"] not in hidden]


def current_read(memories, t, encoding, as_of=None, scopes=None, order="override-then-scope"):
    ms = [m for m in heads(memories, as_of) if valid_at(m, t)]
    if not encoding.startswith("C"):
        return [m for m in ms if in_scope(m, scopes)]
    if order == "scope-then-override":
        return apply_overrides([m for m in ms if in_scope(m, scopes)])
    return [m for m in apply_overrides(ms) if in_scope(m, scopes)]


def main(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    failures, rows = 0, []
    for case in data["cases"]:
        for enc, spec in case["encodings"].items():
            for read in spec["reads"]:
                try:
                    got = current_read(spec["memories"], read["at"], enc, read.get("as_of"),
                                       read.get("scopes"), read.get("filter", "override-then-scope"))
                except ValueError:
                    got = None
                if read.get("expect_error"):
                    ok, ids = got is None, ["error"]
                else:
                    ids = sorted(m["identifier"] for m in got) if got is not None else ["error"]
                    ok = got is not None and ids == sorted(read["expect"])
                if ok and "expect_body" in read:
                    ok = len(got) == 1 and got[0]["body"] == read["expect_body"]
                failures += not ok
                rows.append((case["id"], enc, read["at"][:10], read.get("filter", ""),
                             [i if i == "error" else i[-2:] for i in ids], "ok" if ok else "FAIL", read.get("note", "")))
    for r in rows:
        print(" | ".join(str(x) for x in r))
    print(f"{len(rows) - failures}/{len(rows)} reads match")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("cases.json")))
