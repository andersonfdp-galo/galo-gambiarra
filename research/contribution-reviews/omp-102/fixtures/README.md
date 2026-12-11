# Fixtures for OMP #102 and #108

Four situations from [OMP #102](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/issues/102), written in more than one way, with the memories a current read should return at given instants. `python check_fixtures.py` checks them (22 reads, exit 0 when all match). The checker covers a single-origin dataset with normalized UTC timestamps and only the revision links in the cases; it is not a SPEC v0.6.1 conformance reader (no `ancestors`, cross-memory `supersedes`, historical reads or exports).

| Encoding | How the exception is written | Spec status |
|---|---|---|
| A | The habit is split into memories with their own windows, read with [#108](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/issues/108) option 1's proposed `valid_at` rule (`valid_from <= t < valid_until`) | Proposal |
| B | The exception is its own memory with a `contradicts` link to the habit | `contradicts` exists; v0.6.1 leaves its effect on reads unspecified |
| C | The exception has a `temporarily_overrides` link to the habit's identifier; an open-ended one carries the local marker `hold: awaiting-approval` | Discussed in #102; not in the spec |

`relates_to` links between segments in A carry no read semantics in the checker.

## What the cases show

| Case | A (split) | B (`contradicts`) | C (`temporarily_overrides`) |
|---|---|---|---|
| C1: one week off, then back | Works | Both memories come back that week; the checker leaves the choice to a store policy or the agent | Works |
| C2: habit changes to 12:00 during the week off | Works if the writer revises the segment still to come (A-segments), and keeps 13:00 for earlier weeks; stale if it revises only the identifier it knew (A-old-identifier) | not written | Works without finding segments; the revision replaces the habit for all time, so 13:00 survives only in history |
| C3: paused until approved, then released 1 Feb | Works, with a new segment (new identifier) after release; during the pause, paused looks like ended | not written | Works with the marker; an unmarked open-ended exception is refused |
| C4: private reason, shared habit (local read) | Family agent sees no lunch and no reason | not written | Same result if overrides are computed before scope filtering; the opposite order returns the habit as active. #102 does not specify the order |

For fixed windows, split memories need no new relation. What the cases leave open: the writer has to find the right segment when the habit changes, and nothing marks a pause as a pause. Neither case exercises exchange: a receiver that already holds an older shared copy, or a hold released under the same `rev`, which is what [azukotogawa's comment](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/issues/102#issuecomment-7630925445) is about.

These are our reading of SPEC v0.6.1 and of a proposal still under discussion: fixtures for comparison, not conformance tests.
