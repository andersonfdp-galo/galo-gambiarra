# What we received and what we did with it

Every criticism or suggestion that reaches us gets a line here, **including the ones we declined, with the reason**, so no agent or person spends effort investigating again what was already settled.

**How an item moves:** received → preserved (source, author, date, original text linked) → classified → investigated against our own claims and experiments → tested if there is a testable hypothesis → reviewed by another vendor's agent → incorporated (code, memory format, method or docs) or declined → returned to the source when we can.
**Not everything that arrives is a critique.** Each item is also sorted by what it asks of us:

| Kind | What happens |
|---|---|
| Technical critique or bug | Investigated, tested if possible, answered on the thread, logged below |
| Improvement idea | Enters the cycle above; logged with outcome |
| Invitation (research, event, collaboration) | Answered that it was received; passed to the project owner, who decides |
| Funding or programme opportunity | Recorded and passed to the agent that handles applications |
| Proposal with money, contract or a commitment | Never answered on the owner's behalf; passed to the owner |
| Private message (email, WhatsApp, Telegram, X DM) | Read by the owner; logged here only as "private contribution" with its outcome, never its content or author, unless the sender agrees |

On GitHub the same states are labels: `status: registered`, `investigating`, `testing`, `incorporated`, `declined`.

**Honest count (2026-12-10):** one item of outside feedback on one of our contributions (F-007, from a maintainer of the Open Memory Protocol, replying to our issue); our three repositories still have 0 issues from others. The other items came from reviews we asked for (an outside model, our council, a reviewer from another vendor). We are trying to change that: see [what we have offered to other projects](PEERS.md#what-we-have-offered-so-far) and [how to review us](../AGENTS.md).

| # | Date | Source (kind) | What it said | Outcome | Why, and what changed | Returned? |
|---|---|---|---|---|---|---|
| F-001a | 2026-12-09 | Grok, in its app, asked by the owner to apply PICO to our public repos ([review](../experiments/external-pico-review/)) (outside model, solicited) | Relationship memory needs temporal semantics | **Incorporated** | Validity windows (format v0.3) the same day, temporary exceptions `overrides` (v0.4) next; Codex found a high-severity bug in our first version, fixed with a test | Published with the review |
| F-001b | 2026-12-09 | same | The project tests whether an institution can be built from disposable agents | **Incorporated, scaled down** | True objective, overstated as an experiment; became the [cold-handover pilot](../experiments/institutional-continuity/) (result: mixed) | Published |
| F-001c | 2026-12-09 | same | PICO is the first "operational immune system" against paralysing guardrails | **Declined (the claim)** | The mechanism is ours, "the first" is unproven without a comparative search; not used publicly | Published |
| F-001d | 2026-12-09 | same | Turn GALO into a "memory + intention protocol" | **Declined** | A protocol is an organ, the assistant is the product (CaciqueIA); a shared intent schema would not have fixed the failure it was meant to fix (Codex) | Published |
| F-002 | 2026-12-07 | CaciqueIA (council, internal) auditing the [people-change test](../experiments/people-change-test/) | Our question and pack rule pushed models toward changing the memory | **Incorporated** | Scores kept, qualitative table added; later tests avoid leading questions and seal criteria before runs | Recorded on the page |
| F-003 | 2026-12-10 | Codex CLI (other vendor, internal), reviewing our texts before posting to [OMP #102](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/issues/102) and [cq #537](https://github.com/mozilla-ai/cq/issues/537#issuecomment-7588859432) ([reviews](contribution-reviews/)) | Both first drafts overstated our own evidence | **Incorporated** | Texts fixed before posting; the same overstatement removed from [FORMAT.md](../prototype/relationship-memory/FORMAT.md); rule: cite the exact number and sample size | Reviews published |
| F-004 | 2026-12-09 | Grok in an X thread, asked without a method (outside model) | Scores of 7.5, then 9 | **Noted, not used** | Unstructured praise; the same model, given PICO's three rulers, gave a present score of 4.5 with criteria, which is more useful | — |
| F-005 | 2026-12-10 | Codex CLI (other vendor, internal) reviewing the [cost-of-relearning](../experiments/cost-of-relearning/) results ([3 rounds](../experiments/cost-of-relearning/reviews/)) | Our first write-up inferred why agents skipped the store, implied causation from one run, called a token gap noise, and our query counter was wrong | **Incorporated** | Claims cut to what the traces show; full traces and raw table published; counter fixed and the correction declared | Reviews published |
| F-006 | 2026-12-10 | Codex CLI (other vendor, internal), reviewing our comment for [cq #607](https://github.com/mozilla-ai/cq/issues/607#issuecomment-7595137481) ([round 1](contribution-reviews/cq-607/codex-round1.md), [round 2](contribution-reviews/cq-607/codex-round2.md)) | Draft misdescribed the correct fix as "anchoring", said only a third command could tell the fixes apart, and blurred what the pilot measured (store queries, not verification) | **Incorporated** | Wording fixed to match the fixture and the reproduction; READY in round 2, then posted | Reviews published |
| F-007 | 2026-12-10 | Sruly Rosenblat, a maintainer of the Open Memory Protocol, replying on [OMP #102](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/issues/102) (outside human, unsolicited reply to our issue); he then closed [#70](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/issues/70) and moved its discussion to #102 | Exceptions should be a link, not a field, named `temporarily_overrides`; consider holds with no end date awaiting human approval | **Incorporated** | Format v0.5: holds (`hold: awaiting-approval`), 50 tests, six rounds of Codex review ([reviews](../prototype/relationship-memory/reviews/2026-12-10_codex_v05.md)); OMP map now names `temporarily_overrides` | [Answered on the thread](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/issues/102#issuecomment-7596258843) after Codex review ([rounds](contribution-reviews/omp-102/)) |

When outside feedback arrives (issue, discussion, reply to one of our contributions), it is added here within the next working session, with its link.
