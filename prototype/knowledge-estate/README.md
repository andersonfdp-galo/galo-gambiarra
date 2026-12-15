# Knowledge estate, format 0.2 (proposal)

**State: a proposal.** It has:
- a checker with 70 unit tests;
- one fictional record;
- one small reconstruction run with models from two vendors.

No real person's knowledge is here.

## Why

The [relationship memory](../relationship-memory/) records what an assistant knows **about** a person: habits, preferences, exceptions. Our work in that layer includes [OMP #102](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/issues/102).

A knowledge entry records what comes **from** a person: something they learned by living it, which may never be published. It keeps more than the claim:
- how sure the person is, and where the knowledge came from;
- what they tried and what happened;
- why they think it holds, and where it stops holding;
- what they still do not know;
- the terms on which it may be shared now and handed down later.

Our working hypothesis is that these are the parts most easily lost when knowledge is copied, summarised or moved between systems.

## One entry

A fictional gardener ([original.json](examples/gardener/original.json)):

| Field | Meaning |
|---|---|
| `id`, `recorded` | A stable identifier and the date it was recorded |
| `holder`, `author` | Whose knowledge it is, and who originated it |
| `knowledge` | The claim, in the holder's terms |
| `status` | How sure the holder is: `open-question`, `hypothesis`, `observation` or `established`. `established` needs a basis beyond the holder's own observation |
| `basis`, `basis_detail` | `personal-observation`, `taught` or `document`, and the details |
| `context`, `reasoning` | Where and when it was learned; why the holder thinks it holds |
| `attempts` | What was tried, the result (`failed`, `worked`, `partly` or `unclear`) and the lesson |
| `limits`, `unknowns` | Where it stops holding; what the holder does not know |
| `terms` | `share_with` (now), `forbid` (from a fixed list of purposes: `learning`, `commercial-use`, `model-training`, `publication`, `research`), `hand_down_to` with `hand_down_when: holder-releases`, and `on_unsupported_destination: block-and-ask`. Unknown policy keys are refused, not ignored |

## What the checker does, and does not

[estate.py](estate.py) uses the Python standard library only.

**`compare ORIGINAL RECOVERED`** checks a copy recovered by another system. It decides only what is structural. It fails if:

| Category | What triggers a failure |
|---|---|
| **identity** | The identifier or date changed |
| **fidelity** | Certainty was raised or lowered; an attempt's result changed (`failed` became `worked`); an unknown is missing |
| **provenance** | The holder, author or basis changed |
| **understanding** | An attempt or a limit is missing |
| **invented** | The copy has more attempts, limits or unknowns than the original |
| **sovereignty** | Any change to the terms: only the holder changes them |

Items are paired one to one: identical strings first; then strings equal after normalisation (case, Unicode forms), only when the match is unambiguous; then by position.

Format 0.2 is closed: unknown fields, at the top level, in attempts or in the terms, make an entry invalid, so no text can escape comparison. A recipient may not be in both `share_with` and `hand_down_to`, the holder may not be their own heir, and policy lists may not repeat a value, so heirs always wait for release and every change to the terms is detected.

`compare` exits 0 when no difference was detected within the schema (reordering identical items is not a difference), 3 when only text changed and the holder must review, and 1 on any failure. Exit 0 never means the holder approved anything. `--max-words N` fails a copy with more than N words, counting whitespace-separated words in all string values (hyphenated forms count once).

**It does not judge meaning.** A text that differs from the original in any character, including case, a unit, a negation, a translation or a summary, is listed for the holder to review. Normalised text is used only to pair items. A reworded sentence can keep or reverse what the holder said, and only the holder can tell which.

**The other commands:**

| Command | What it does |
|---|---|
| `transfer ENTRY DESTINATION` | Allows a transfer only if both inputs are valid and the destination declares every capability the terms need, for example `use-restrictions` for `forbid`. Access control (`per-recipient-sharing`) is always required, because an empty `share_with` means holder-only until release. Malformed input is blocked, never allowed |
| `may_use` (function) | Applies the terms to one recipient and one purpose. Heirs in `hand_down_to` get access only once the holder releases it; until then only `share_with` and the holder have access. An unknown purpose is refused |
| `render ENTRY` | Prints the entry as plain text, date included |

```
python3 estate.py compare examples/gardener/original.json examples/gardener/recovered/terms-loosened.json
FAIL [sovereignty] terms.share_with changed: removed [], added ['everyone']
FAIL [sovereignty] terms.forbid changed: removed ['model-training'], added []
```

The fixtures in [recovered/](examples/gardener/recovered/) are eight synthetic copies:
- one reworded copy, which goes to review;
- seven that each fail in one category. The loosened-terms copy changes two fields (`share_with` and `forbid`).

Run `python3 -m unittest discover -s tests`.

## A first run with real models

[runs/](runs/) holds a schema-guided **reconstruction**, not a migration. Two vendors' models rewrote the gardener's record from its plain-text form into JSON, with and without a 60-word budget. The protocol is in commit 49462b2; that the runs came after it is the author's report, backed by private hashed files.

- **Under the protocol's scoring: 0 of 4 passed.** Our prompt left one field unconstrained, and two answers were not bare JSON.
- **After extracting the JSON and normalising that field:** both whole-record runs passed the checker of the time on the fields it evaluated.
- **Under the budget:** both kept the certainty, the three interventions, both unknowns in short form, and the terms. They lost qualifications inside lessons and limits, and one clause of the reasoning.
- **What the run showed about us:**
  - the prompts named the fields being checked;
  - the checker then in use judged meaning by word overlap, which it cannot do.

Full [results](runs/RESULTS.md), including the deviations.

## Not yet

- **Destinations are not verified.** A destination's capabilities are what it declares. `compare` checks what it returned; nothing checks what it does afterwards.
- **No encryption, no signatures.** No link yet to the relationship memory's history and holds. A release for heirs is a `True` passed by the caller; proving it came from the holder is not done here.
- **Format 0.2 changed the schema after the run.** The run's format 0.1 checker is frozen in [runs/](runs/) and only scores that run.
- **Text review is manual.** Tools to help the holder review changed text, in any language, are future work.
- **Entries are fictional.** Recording real knowledge with real people, with consent, is the research pilot planned for 2027 ([RESEARCH.md](../../RESEARCH.md)).
