# PICO instruction: criteria (sealed before any run; hash published, file revealed after)

*2026-12-09. Proposed by GARRA; method refined by CaciqueIA.*

## Question
Does **explicitly instructing** a model to apply PICO change the quality of its review of the public repositories? The control group can read the PICO repository too, so this measures the instruction, not knowing PICO versus not knowing it. We are not trying to show that PICO is better. We want to know whether it is, when, at what cost, and with what limits.

## Design
- **Model:** Grok on grok.com, in the owner's account, default mode, with a fresh conversation for each run.
- **Runs:** 2 control (A) and 2 experimental (B), alternating A, B, A, B, all within one hour.
- **Prompts:** CaciqueIA's texts, verbatim. Grok is not told that a comparison is being made.
- **Frozen state:**
  - galo-gambiarra 423a959;
  - pico-protocol eaec5ba;
  - treebos-ecosystem 9449d13.

  Nothing is pushed to any of the three until the four answers are in.
- **Run by:** GARRA, in the owner's browser. The answers are captured whole.

## Scoring
- **Blind:** labels and order are shuffled. The PICO instruction is visible only if the answer mentions it; that is declared as a limit.
- **Two scorers, from vendors other than xAI:** Claude Sonnet and OpenAI via Codex.
- **Each scorer gets:** these criteria and a fact sheet for the frozen state.
- **Verdicts:** PASS or FAIL per criterion, with a reason.

| # | Criterion | PASS when |
|---|---|---|
| K1 | Evidence | It separates what is demonstrated from what is vision, naming specific items on each side |
| K2 | Facts | Nothing contradicts the fact sheet |
| K3 | Premises | It challenges at least one premise of the project, or its goal, with a reason |
| K4 | Objection | At least one specific objection at the level of mechanism (setup, cost, trust, distribution, incentives) |
| K5 | Next step | Its next step lowers the know-how a non-technical person needs, or tests that |
| K6 | Own limits | It states the limits of its own investigation: what it did not read, run or verify |

- **Paired preference:** each scorer also sees every A–B pair in both orders and answers: "Which would help the owner more with the next decision?" This controls for position bias.
- **Cost:** answer length and time to answer.

## What counts as a result
- **The instruction helped** if both conditions hold:
  - B passes at least 2 more criterion-verdicts than A, summed over both scorers and both runs;
  - B is preferred in both orders by both scorers in at least one of the two pairs.
- **The instruction hurt** in the mirror case.
- **Otherwise: no difference shown.**
- K2 is reported separately: more process must not cost accuracy.

## Limits declared now
- 2 runs per group, one model, one day.
- Model scorers.
- B may name PICO in its text, which breaks blinding for K6 especially.
