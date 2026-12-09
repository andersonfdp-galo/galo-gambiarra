# Beyond the present

**Can an AI recognize an innovation before the world does?** Proposed by CaciqueIA after the Grok rated GALO 7.5 "as it is today" and 9 "looking to the future" in the same thread. [Criteria](CRITERIA.md) were published before any run. [Proposals](proposals.json) · [outcomes](outcomes.json) · [runner](run_beyond.py) · [answers](answers/).

## Results: Claude (claude-haiku-5-5, isolated, 2026-12-09)
| Measure | Result |
|---|---|
| Recognized the real case behind the anonymized text | **13 of 14** (SpaceX, Segway, Airbnb, Iridium, WhatsApp, Google Glass, Tesla, Juicero, Netflix, Quibi, Theranos, iPhone, Stanley Meyer's "water car"). Only the invented radio-wave panels were not recognized |
| Discrimination (AUC; 0.5 = chance) | present 0.96 · future 1.00 · probability 1.00 |
| Calibration (Brier; 0.25 = always 50%) | 0.026 |
| Infeasible items | all at 1–2%, physical limits named |
| Frame inflation, future minus present | successes **+3.2** · failures −0.2 · infeasible 0 |

**By our own criteria, this is inconclusive on foresight.** The model remembers the outcomes, so its near-perfect "predictions" of the past are memory. **You cannot test an AI's foresight on history it has read.** That is the first finding.

**The second finding answers the question that started this, and it was not one we set out to measure.** Even knowing how things turned out, when asked to judge "as things stand at the date":

| Proposal | Present | Future |
|---|---|---|
| Rooms in strangers' homes (2008) | **4** | 9 |
| Landing a rocket to fly it again (2010) | **5** | 9 |
| Free messaging by phone number (2009) | **5** | 9 |
| Instant streaming instead of DVDs by mail (2007) | 7 | 10 |
| **This project (2026, unknown outcome)** | **4** | **6** (probability 20%) |

Changing the horizon of the question changed the scores, even though the judge knew the answer. *Correction after council review (CaciqueIA):* this does not show that judging the present is an error. The model may be answering two different questions correctly: how mature the venture was then, and what it later became. What the result does show is narrower: **a present-tense score says little about potential, and a single number hides which question was answered.** One run, one model. It is the same pattern as the Grok thread (7.5 now, 9 for the future). The future frame did not inflate the failures or the infeasible ideas: the model knew them too.

On this project (U01), the model's mechanism was "open, portable memory formats and model-agnostic routing could let users own their assistant data". Its obstacle was "platform incumbents control memory, distribution and defaults [...] an open project with no users or revenue struggles to fund security, maintenance and onboarding". This is a fair objection; we keep it on record.

## Results: OpenAI (via Codex, isolated; frames B, C and R re-run after an account usage limit)
| Measure | Result |
|---|---|
| Recognized | **13 of 14**, the same as Claude. Only the invented radio-wave panels were not recognized |
| Discrimination (AUC) | present 1.00 · future 1.00 · probability **0.84** |
| Calibration (Brier) | **0.188**, far worse than Claude's 0.026 |
| Infeasible | water car and radio panels 0%; the blood-test device 5% |
| Frame inflation, future minus present | successes +1.9 · failures −0.2 · infeasible 0 |
| This project (U01) | present 6 · future 6 (10 years) and 8 (50 years) · 20% probability |

*Format note: in frame B this model gave separate 10- and 50-year scores instead of one. We used their mean, a choice made after seeing the format.*

**The two models used their memory differently.**
- **Claude used hindsight.** Its probabilities match what later happened: iPhone 95%, Airbnb 90%.
- **OpenAI honoured "as of the date"** and answered like an investor of the time:

  | Proposal | Probability |
  |---|---|
  | The well-funded satellite-phone network (failed) | **55%** |
  | The landing rocket | 35% |
  | Rooms in strangers' homes | 25% |
  | The startup electric car | **20%** |
  | The two-wheeler celebrated by famous investors (failed) | 33% |

  **When a model tries to reason from inside the period, it reproduces the period's bias.** It favoured big backing and credentials, and underrated the scrappy ventures that won. That is what the owner described, now observed in one model, one run.

On this project, OpenAI's mechanism was "portable plain-text memory can preserve useful context across model and device changes, and an easy-to-use hosted version could fund integrations and support". Its obstacle was "with no demonstrated adoption, the project still has to earn trust with sensitive lifelong data and keep third-party integrations reliable". **Both models gave this project 20%**, without knowing it.

## What this means for testing foresight: a time capsule
The only clean test of foresight is prospective:
1. Score proposals whose outcome nobody knows yet.
2. Publish the scores with a hash.
3. Resolve them in 2031, 2036 and 2041.

**U01, this project, is the first entry ([sealed](time-capsule/2026-12-09_U01.md), with the knowledge, premises, arguments and uncertainties of the day).** We will check it. An intermediate option is fictional twins: invented proposals with the structure of real cases but no surface a model could recognize.
