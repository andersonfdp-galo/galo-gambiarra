# Does telling a model to apply PICO change its review?

**Status:** pilot run on 2026-12-09.
- 4 answers from the Grok on grok.com: 2 control runs and 2 with the PICO instruction.
- Blind scoring by Claude Sonnet and by OpenAI via Codex.
- Proposed by GARRA after the [external PICO review](../external-pico-review/); method refined by CaciqueIA.

**How the criteria were sealed:**
- The [criteria](CRITERIA.md) were written before any run. Only their SHA-256 was recorded, in a timestamped local commit at 17:20 BRT (`b9005029…0d05d59`). They stayed unpublished, so the Grok could not read them while it investigated the repositories.
- `shasum -a 256 CRITERIA.md` on this file gives the same hash.
- The [fact sheet](FACTS.md) was written after the runs and before scoring.

## How it ran
| | |
|---|---|
| Model | Grok, grok.com, default "Fast" mode, **private chats**, so no memory from the owner's earlier conversations. Each run in a fresh chat |
| Run by | GARRA, in the owner's browser. **The owner did not carry any message**: this was the first council experiment without human middleware between the agents |
| Order | A1, B1, A2, B2, from about 17:21 BRT, all within half an hour |
| Frozen state | galo-gambiarra `423a959`, pico-protocol `eaec5ba`, treebos-ecosystem `9449d13`; nothing was pushed until the four answers were in |
| Prompts | CaciqueIA's texts, word for word. B adds: "Aplique à sua própria investigação o protocolo PICO… separe os níveis de evidência F1 a F5, questione as premissas e o objetivo, diga o que existe e o que é visão, e não simule revisão que não fez." Typed as a single paragraph |
| Answers | [answers/](answers/), whole. Only the owner's name and profession were replaced with "[owner]" |

## Result
PASS counts per answer (6 criteria):

| | Sonnet | OpenAI | Total |
|---|---|---|---|
| A1 control | 3 | 4 | |
| A2 control | 3 | 4 | **A = 14** |
| B1 PICO | 3 | 4 | |
| B2 PICO | 4 | 5 | **B = 16** |

Paired preference ("which would help the owner more with the next decision?"), asked in both orders:
- **Pair 2:** both scorers chose B2 in both orders.
- **Pair 1:** OpenAI chose B1 in both orders. Sonnet chose whichever review came second (position bias).

**By the sealed rule, the instruction helped.**
- B passed 2 more criterion-verdicts than A: exactly the threshold.
- B was preferred in both orders by both scorers in one pair.

The margin is the smallest the rule allows.

## What the totals hide: the instruction moved the focus
| Criterion | A (4 verdicts) | B (4 verdicts) |
|---|---|---|
| K1 Evidence: what exists versus what is vision | 4 | 4 |
| K2 Facts | 4 | 3 |
| K3 Questions the project's premises | **0** | 2 (B2 only) |
| K4 Mechanism-level objection | 2 | 3 |
| K5 **A next step that lowers the know-how of a non-technical person** | **4** | **0** |
| K6 States the limits of its own investigation | **0** | **4** |

- **Gained: honesty about its own limits.** Every PICO answer said it ran no code and verified no tests ("Não executei nenhum código…"). No control answer did. The instruction asked for exactly this, and the PICO answers name PICO, so the blinding for K6 is weak. That limit was declared in the sealed criteria.
- **Lost: the person.** Every control answer proposed a next step for a non-technical person, such as putting Rose on a real Telegram for someone outside the team. No PICO answer did. Their next steps were about the team's own process: the Grok Bot test, the offline queue, measuring the agents' handoffs.
- **Premises, partly.** B1 questioned the premises **of its own investigation** (are the repositories enough? what counts as "the project"?), not the project's. Only B2 questioned the project's thesis. It said, for example, that no non-technical person has yet used the system end to end.
- **Cost:** the PICO answers were longer, about 1,430 words against 860 to 1,170.
- **One factual slip in B2:** it listed validity as still open when v0.3 had just added it (Sonnet's verdict).

## What we learn
1. **Applied to a review, PICO made the Grok more honest about what it did not verify.** Both scorers found that more useful for a decision.
2. **It also pulled attention toward method and process, away from the person the product is for.** For a project whose first principle is human-centered, this is the most important finding.

   We take it as a warning about PICO itself. A protocol about rigor can crowd out the question "and what about the person?". That question is not in PICO's F1–F5 checklist; it lives in GALO's [rulers](../../docs/vision/ZERO_STARS.md).
3. **A side discovery: our documentation was out of date.** Both answers that cited "v0.2, 23 tests" were repeating two pages of ours that had not been updated after v0.3. The fact sheet counted either number as correct. The pages were fixed the same day.

## Limits
- 2 runs per group, one model, one day, "Fast" mode.
- The scorers are models, and one showed position bias.
- The control group could also read the PICO repository, so this measures the explicit instruction, not knowing PICO.
- B names PICO in its text, which breaks blinding for K6.

## If run again
- Add to the PICO prompt: "and say what this means for the person who will use the assistant". Then see whether K6 rises **without** K5 falling.
- Use more runs.
- Score K5 with a human reader from outside the team.
