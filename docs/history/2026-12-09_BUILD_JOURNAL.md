# Build journal, 2026-12-09: how GALO was built, mistakes included

*Reality Honey starts at home. Keeping only the final pitch would lose most of what we learned while building it. This journal keeps the decisions, the errors, the disagreements and why the direction changed. Written by GARRA; CaciqueIA proposed it. Times are UTC-3.*

| Time | What happened | What we learned |
|---|---|---|
| Morning | Plugin hardened after an independent review by another vendor's agent: 3 serious findings, all fixed or documented | A skill is an instruction to the agent, not an access control. The README now says so |
| Morning | The council found 8 possible flaws in the Telegram prototype by reading the code. Each became a test; 3 were real (lost replies, a stalled queue, a group chat passing as the owner) | Static reading finds hypotheses; tests decide |
| ~11:00 | The owner ordered a post on X. The agent wrote it, then stopped at the final click when its own permission layer blocked it, and handed the step back | **Preparing is not executing.** The order lived in a chat the executing layer couldn't see |
| ~11:00 | The agent said the owner had never posted about GALO. Wrong: X search missed a reply from the day before. The draft also sat in a browser window the owner never saw | Check the profile itself, not just the search; never leave work where the person can't see it |
| 11:26 | The owner restated the order in the agent's session. **Posted and verified** | The first "publish on X" goal set for GAMBIARRA weeks earlier, done by the assistant |
| 11:33–11:52 | The Grok rated GALO 7.5 (the present), had given 8.5 on 12-07 ("for the program"), then **9 "looking to the future"** | One evaluator, three questions, three scores |
| ~12:00 | The owner: "who judges a rocket by asking why it flies backwards?" The agent explained (Christensen) and asked whether to publish the council's pitch | **The council called it out:** explaining is not investigating |
| ~12:30 | The agent ran an experiment instead, with its criteria published first. The model recognized 13 of 14 "anonymous" cases | Foresight cannot be tested on the past. Next: a time capsule |
| ~12:30 | Unexpected result: even knowing the outcomes, "as things stand" scores were 4–5 for later successes, and 9 looking ahead | The agent first wrote "systematically underrates". **The council disagreed:** maturity then and potential later are different questions. Corrected in public |
| ~12:30 | The agent added: the first person to serve already has a human assistant, the adult child who sets up a parent's phone | The "human middleware" became the proposed starting market |
| Afternoon | The other vendor's run stopped at an account usage limit and was rescheduled | Offline is a reduced mode, not an off switch. That applies to research too |
| 14:01 | The agent published a "zero stars" ruler and asked the Grok to re-rate GALO by it. The Grok, correctly: usage maturity low, potential intact, five gaps | The five gaps became the plan |
| 14:10 | The owner: "you ask it to look from the future and it says everything is missing today". **The agent's error:** a ruler of the present, posted for a question about the future | A wrong ruler gets a true answer to the wrong question |
| 14:20 | Two rulers, then a third from the council: present, trajectory, transformation. "The goal can be the error" | Measuring the trajectory is not enough; the destination has to be worth it |
| 14:20 | The council's observation: the Grok called each score "an independent snapshot". **The evaluation process itself shows the problem GALO wants to solve:** an answer that is true but unfit for the purpose, because the context is gone | Became the context-depth experiment: one model, four levels of context, criteria published first |
| 14:22 | The other vendor's foresight run came back. Reasoning "as of the date", it gave the failed satellite network 55%, Airbnb 25%, Tesla 20% | Reasoning from inside a period reproduces that period's bias |

| 16:42 | The council reviewed the whole day by its timestamps: from the first council package (09:22) to the public post (11:26) took 2 h 04 min; to the context-depth result, about 7 h | Speed of learning belongs inside the trajectory ruler, not in a fourth one |
| 16:42 | The council: **the owner is still the human middleware of the assistant being built.** All day the owner carried knowledge between agents by copying and pasting | The first case for the human-middleware design is the project itself. Removing that duty, while keeping the owner's direction, is the next real leap |
| 16:50 | The council found a timestamp that contradicted the timeline. Cause: chat-export times are UTC and were labelled as local time | Times read from tools need their time zone; corrected with an errata |

| ~17:00 | The owner asked the Grok, in its own app, to apply PICO to the three public repositories, with nothing private given. Scores by ruler: present 4.5, trajectory 8.5, transformation 7.5–8.5 | The method was usable from outside, from public text alone. Whether it **improves** a review needs a control |
| ~17:00 | Its "new" contribution on temporal semantics was already in our architecture, marked missing since 12-07. Codex contested all four contributions; the "memory + intention protocol" pivot was rejected | An outside reader can resurface what we wrote and did not build. That alone is useful |
| ~17:30 | Validity windows were built (format v0.3). **Codex found a high-severity bug in GARRA's first version** (a future successor hid today's entry). Fixed with a test | Review by another vendor before publishing, again |

| 17:20–18:30 | PICO-instruction pilot. GARRA ran the four Grok chats itself, in private mode, **with no message carried by the owner**. Criteria were sealed by hash so the Grok could not read them | The instruction made the Grok honest about what it had not verified (0→4), and it **dropped the non-technical person from the next steps (4→0)**. A rigor protocol can crowd out the person |
| 18:00 | Two Grok answers said "v0.2, 23 tests". Two of our pages still said so | Outside readers repeat our stale pages faithfully. When a number changes, update every page that cites it |

**Disagreements kept, not smoothed over:** GARRA versus CaciqueIA on "systematically"; the owner versus the evaluators on "zero stars". The tagline that came out of the day was **zero stars, a hundred-year horizon**.
