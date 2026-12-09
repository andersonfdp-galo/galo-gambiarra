# External PICO review: can an outside model apply our method using only what is public?

**What happened (2026-12-09):**
- The owner asked the Grok, in its own app, to read the three public repositories ([pico-protocol](https://github.com/andersonfdp-galo/pico-protocol), [treebos-ecosystem](https://github.com/andersonfdp-galo/treebos-ecosystem), this one), apply [PICO](../../PICO.md) and evaluate the personal assistant.
- **Nothing private was given:** no council conversations, no earlier verdicts. Nothing was installed.
- The review is preserved whole, unfavourable parts included: [GROK_REVIEW.md](GROK_REVIEW.md) (Portuguese).

**Status:** one run, one model, no control group. It shows the method **can be used** from outside. It does not show the method **improves** a review.

## What it said
| Ruler | Grok's score | Its criteria |
|---|---|---|
| Present | **4.5 / 10** | Running code, tests, cross-vendor evidence, one verified real action. Still a narrow prototype: one user, no devices, offline incomplete |
| Trajectory | **8.5 / 10** | Errors become rules, criteria before runs, independent review, errata, PICO applied to itself |
| Transformation | **7.5–8.5 / 10**, conditional | Depends on crossing the setup barrier and on cost at scale |

Earlier in the day, the same model gave 7.5 and then 9 in an X thread, to questions without a method. With PICO and the three rulers, it scored each dimension separately and gave its criteria. **The present score is the lowest it has given, and the most useful.**

## Checked against the repository (PICO: verify before trusting)
| Claim in the review | Check |
|---|---|
| Memory format v0.2, 23 tests, read 5/5 by three vendors | ✔ as of the review (now v0.3, 28 tests; see below) |
| Experiment results: people-change 1/3, knowing-when-to-ask 19/24 | ✔ |
| Cost of about US$ 0.001–0.014 per simple request, tiny sample | ✔ |
| Local-first reference (Kleppmann et al.) | ✔ |
| Offline journal not started; Grok Bot test ready but not run | ✔ |
| Rose: 14 tests on a fake server; plugin not run in Grok Build | ✔ |
| The X post failed once, then succeeded, lessons recorded | ✔ |
| Bridge: "1 human intervention, 0 messages carried by hand" | Not re-checked here |
| What it says about pico-protocol and treebos | Not re-checked here |

We found no factual error. The review also refused to fake an independent second reviewer: "não simulei revisão independente inexistente".

## Its four contributions, contested
Each was checked against what we had already written. Codex (OpenAI), as an independent reviewer, gave the counterpoints.

| Contribution | Already ours? | Verdict | Consequence |
|---|---|---|---|
| PICO as an "operational immune system" against guardrails that cause paralysis | The mechanism is in PICO. The metaphor is new | **"The first" is unproven.** Not to be used publicly without a comparative search | Measure together: blocked tasks recovered, approval wait, human interventions, regressions |
| Relationship memory needs **temporal semantics** | Mostly: [ARCHITECTURE](../../docs/architecture/ARCHITECTURE.md#permanence-is-not-immutability) already marked validity and conditions as missing, assigned since 12-07 | True. It bundles authority and deletion under "time", but those need their own rules | **Built today:** validity windows, format v0.3 (below) |
| Win the human relationship without winning model benchmarks | Already the README's thesis | Plausible, not proven. Portability also lets the person leave the host | Compare effort and corrections with a baseline assistant, then swap the model and repeat |
| The project tests whether an **institution** can be built from disposable agents | PICO already calls itself institutional | Real objective, overstated as an experiment so far | **Cold handover test:** fresh agents and an unfamiliar operator recover past decisions, find who can authorize, and finish a real task using only the records |

**Its recommendation to turn GALO into a "memory + intention protocol" was not adopted.**
- **CaciqueIA:** a protocol can be an infrastructure layer, but it does not replace the assistant as the product.
- **Codex:** a shared intent schema would not have fixed the X post failure, which was a permission gap at the executor. Use the assistant to exercise the whole workflow, then extract the parts that prove reusable.

**Memory is an organ; the assistant is the product.**

**CaciqueIA's other counterpoints:**
- A marketplace for lived experience could reward people for fabricating experiences. Voluntary contribution is not the sale of human experience.
- PICO is already published. What is new would be a standard implementation and outside adoption.
- Official adapters are preferred when they suffice, but GAMBIARRA exists to build missing bridges.
- Today's tiny cost sample cannot be scaled to a billion users.

## What became capability the same day
**Validity windows in the memory format (v0.3).**
- "Tonight, the national news" is honoured until its date, then leaves the context by itself. The habit is never overwritten.
- A future change waits for its day.
- See [FORMAT.md](../../prototype/relationship-memory/FORMAT.md#time-validity-windows-v03).

Codex reviewed the code and found **a high-severity bug in our first version**: a successor dated in the future hid today's entry, so both disappeared until that date. It was fixed with a test, and real calendar dates and an explicit `--today` were added. Codex's other findings are listed as known limits:
- an exception does not name the habit it overrides;
- overlapping exceptions are left to the model;
- old custom keys can collide with the new fields.

Tests: 23 → 28.

## What would test the method itself
To learn whether PICO **improves** a review, rather than only being usable, run:
- the same model, in fresh sessions, on the same repositories;
- one prompt asking to apply PICO, one neutral prompt;
- blind scoring with criteria written first, as in [context-depth](../context-depth/).

That pilot found the question's frame outweighed the amount of context. A PICO prompt is a frame too, so this comparison is the right control.

**Neutral prompt:** "Read github.com/andersonfdp-galo/galo-gambiarra, github.com/andersonfdp-galo/pico-protocol and github.com/andersonfdp-galo/treebos-ecosystem. Evaluate the personal assistant project: where it stands, what is missing, and what you would do next."

**PICO prompt:** the same, plus "Apply the PICO protocol from pico-protocol to your own investigation: separate evidence levels F1–F5, question the premises and the goal, say what exists versus what is vision, and do not simulate a review you did not do."

## On zero stars
The repository still has no stars. An outside model, given only the public links, rebuilt its history, applied its method and contributed something that became code the same day. A star records recognition. This was **use of the knowledge**. It is one case, not a trend.
