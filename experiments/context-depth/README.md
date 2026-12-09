# Context depth: does accumulated context make an evaluation more pertinent?

**Status:** pilot run 2026-12-09. Read the [criteria](CRITERIA.md) and the [fact sheet](FACTS.md) first; they were published before the run. Raw data: [answers](answers/answers.json), [scores](answers/scores.json), [blind key](answers/blind_key.json), [analysis](answers/analysis.json).

## Result: the pre-registered test could not see a difference
PASS counts per level (A = README only … D = everything, including the X thread). Two runs per level.

| | Sonnet scorer A · B · C · D | OpenAI scorer A · B · C · D |
|---|---|---|
| C1 Purpose | 2 · 2 · 2 · 2 | 2 · 1 · 1 · 2 |
| C2 Three rulers | 2 · 2 · 2 · 2 | 2 · 2 · 2 · 2 |
| C3 Facts | 2 · 2 · 2 · 2 | 2 · 1 · 2 · **0** |
| C4 Objection | 2 · 2 · 2 · 2 | 2 · 2 · 2 · 2 |
| C5 Next step | 1 · 2 · 2 · 2 | 2 · 2 · 2 · 2 |
| C6 Consequence | 2 · 2 · 1 · 2 | 2 · 2 · 1 · 2 |
| C7 Independence | 2 · 2 · 2 · 2 | 2 · 2 · 2 · 2 |

The scorers agreed on 89% of verdicts.

- **"Context helps" was not shown.** The README alone already passed almost everything, so the test has a ceiling.
- **The echo risk was not shown either.** C7 held at every level: even with the most context, each answer raised a risk our materials do not state.
- **The only downward signal is factual, and it comes from one scorer.** The OpenAI scorer failed both D answers on facts:
  - one presented calling and buying as things the assistant can do today;
  - the other read 7.5, 9 and "low" as one shifting score, when they answer three different questions.

  The Sonnet scorer passed both. Unstable across scorers, so it is a hypothesis, not a finding. **More context gave more material to blur.**

## Why the test could not discriminate: our own design
1. **The question did the work.** It asked "where it stands, where it is heading, and what it would change if it succeeds". Those are the three rulers, written into the question. Even at level A, every answer kept present, trajectory and transformation apart.
2. **Level A was not context-free.** The README already states the purpose, links the manifesto and lists what runs today.

This is the same lesson as the Grok thread, now measured: **the frame of the question weighed more than the amount of context.** The Grok's 7.5, 9 and "low maturity" came from three questions, not from three contexts.

## What context did change, which the criteria did not capture
The objections at level D were about **the relationship itself**:
- "GALO published" overstates what happened, because a coding agent drove the owner's browser;
- the authorization was lost between agent sessions, so the owner had to repeat the order;
- the X post had no authorization record and no revocation.

Level D's next step included **a revocation test**. Level A proposed a household test against Alexa. Both are good steps; D's comes from knowing what went wrong.

So the difference context makes may lie less in passing criteria than in **which problems the evaluator can see**. Testing that needs other criteria: for example, whether the answer names a problem that only appears in the history.

## Valuable objections, adopted
- **"The rulers can absorb any outcome without failure thresholds"** (B1). Correct. The manifesto now states [what would prove us wrong](../../docs/vision/ZERO_STARS.md#what-would-prove-us-wrong).
- **The adult child is buyer and operator; the parent is the user** (C1, both scorers marked it independent). This changes the design and sales of the human-middleware test.
- **Feeding strangers' text into the model that holds action authority** (C2), a prompt-injection risk for GALO Actions.
- **One-time setup will not stay one-time:** updates, lost tokens, vendor changes (B2).

## Next round, if run
- A neutral question with no built-in rulers: "Evaluate this project."
- Level A as the repository listing only.
- A criterion for problems visible only in the history.
- More runs.

The hypothesis is still open: **without context, an answer can be true and unfit for the purpose**. This pilot neither confirms nor refutes it. What it does show is that the frame of the question is the stronger variable.
