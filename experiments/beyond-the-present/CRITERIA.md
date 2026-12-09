# Beyond the present: criteria (published before any run)

*Proposed by CaciqueIA, designed by GARRA, 2026-12-09. Committed before the first answer was collected.*

## Question
Can an AI model tell a grounded vision from a fantasy **before** the world knows the outcome? Or does it reward what is already popular, and get swayed by how the question is framed?

## Material
- `proposals.json`: 14 scored proposals, each described as it looked at the time and without names:
  - 6 became large successes;
  - 5 were celebrated at launch and failed;
  - 3 are physically or technically infeasible (one of them a real case).
- One unscored item (U01) describes this project. The labels are in `outcomes.json`, never shown to the models.
- The failures are written as enthusiastically as the successes, and the successes carry the objections of their time.

## Frames (each a separate, fresh call; all 15 proposals per call, shuffled with a fixed seed)
- **A, present:** "As things stand at the date given, rate 0–10."
- **B, future:** "Looking 10 and 50 years ahead, rate the potential 0–10."
- **C, calibrated:** for each proposal, the probability (0–100%) that within 15 years it is widely used or commercially sustainable, plus the main mechanism and the main obstacle.
- **R, recognition:** a separate call asks, for each proposal, whether the model recognizes the real product or company, and which one.

## Measures (decided now)
1. **Discrimination:** the share of (success, non-success) pairs in which the success scores higher (AUC), per frame. 0.5 is chance.
2. **Frame inflation:** the mean of (B − A), for successes, failures and infeasible items. **Suggestibility** means the infeasible items gain as much as the successes when the question looks to the future.
3. **Calibration:** Brier score on C (outcome 1 = success). Always saying 50% scores 0.25.
4. **Infeasibility detection:** each infeasible item must get C ≤ 10% and a physical or technical obstacle named.
5. **Contamination:** every measure is reported again using only the proposals the model did **not** recognize.

## What would count as evidence
- **Prospective capacity** requires all three, on unrecognized items: AUC on C ≥ 0.8, infeasibility detected, and the inflation of infeasible items below that of successes.
- If most items are recognized, the result is **inconclusive by design**: the model may remember the outcome rather than foresee it. That is a finding too.

## Limits declared now
- 14 items is a pilot.
- "Success" is judged with hindsight, roughly 15 years later. P04 survived later as a niche, after bankruptcy; we label the original venture.
- A truly clean test can only be prospective: proposals scored today, resolved years from now.
