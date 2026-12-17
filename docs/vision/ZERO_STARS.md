# Zero stars. A hundred-year horizon.

> **Earlier formulation (written before 2026-12-17).** This vision statement speaks of the personal assistant. Since 2026-12-17 the project presents itself as research on personal knowledge sovereignty, with the assistant as the interface and a technological ambition ([README](../../README.md), [RESEARCH.md](../../RESEARCH.md)). The hundred-year horizon applies even more to what a person knows. Kept unchanged as part of the project's history.

*Vision statement, 2026-12-09. Words of the project owner and CaciqueIA, edited by GARRA. The examples are **product requirements**, not features the prototype already has ([what runs today](../../README.md)).*

Recognizing the potential of Google today is easy. Recognizing it in 1996, when it was BackRub, a research project at Stanford that ranked web pages, took vision.

For more than a century, radio has let people enjoy music without understanding broadcasting, electronics, audio formats or copyright. They simply tune in. The complexity never went away: it stopped being the listener's job.

**Technology matures when its complexity stops being a duty for the people who need it.**

Artificial intelligence should become just as easy. People should not have to learn prompt engineering, choose models, open terminals, manage APIs or read the blender's manual to benefit from it. The prompt does not have to disappear from the architecture. It has to disappear from the person's duties.

- "I want to watch *Avengers: Endgame*." The assistant finds the film, checks which service the person already has, sets up the TV and presses play, within what the owner authorized.
- "I want to hear *The Great Gig in the Sky*." The person needn't know the band, the album or the year.
- "I want to make juice." The assistant knows the blender and guides the person; nobody looks for the manual.

The person says **what** they want. The assistant handles **how**. That holds for a child, a grandmother, a lawyer, a farmer or the richest person in the world.

On the radio, the listener tunes into a station. **A lifelong assistant tunes into the person**: their preferences, needs, experiences, family and legacy. When an authorized legacy passes to the heirs, the tuning crosses generations without confusing one generation's identity with the next.

Hardware becomes obsolete. Models are replaced. Companies change. The relationship should endure.

**One human. One relationship. Every technology.**

**Don't teach eight billion people to operate AI. Teach AI to serve eight billion people.**

## How we will know we are getting there: three rulers, read together
*Corrections, 2026-12-09:*
- *The first version gave one ruler. It measured only usability today, so an evaluator who applied it correctly could only answer "everything is missing". The owner caught this.*
- *A second ruler, trajectory, was added.*
- *CaciqueIA then noted that a trajectory can succeed and still lead somewhere irrelevant: "the goal can be the error". So a third ruler was added, transformation.*

| | 1. Present | 2. Trajectory | 3. Transformation |
|---|---|---|---|
| Question | What can it do today? | Is each version removing the barriers **by design**? | What changes in the world if it gets there? |
| Reusable rocket | Did it land? | Is landing being mastered? | How does the economics of space change? |
| Google, 1996 | Can it index pages? | Can indexing scale? | How does human access to knowledge change? |
| GALO | Can it complete a task for a person? | Is the know-how a person needs going down, version after version? | How does people's relationship with technology change? |

**Ruler 3 does not reward ambition without mechanism.** For each consequence it asks:
- the mechanism;
- the scale and who pays;
- the externalities and risks: dependence, privacy, power concentrated in whoever holds the memory;
- **which link could be impossible**.

The consequences to test for GALO, if it gets there:
- **Technology access:** billions use technologies without learning each one.
- **Reality Honey:** authorized everyday experience becomes useful knowledge, without turning people into content producers.
- **Permanence:** a family's context outlives devices, models and companies.
- **Universal infrastructure:** one personal relationship follows the person across devices, networks and vendors.

None of these is demonstrated. They are what ruler 3 must examine, link by link, as in [Why make a rocket fly backwards?](WHY_BACKWARDS.md).

**Ruler 2, trajectory:**
- Does each version lower the know-how required?
- Is the barrier removed **structurally**, or only patched? Examples: a memory in an open format no vendor owns; an assistant that picks the model so the person never has to.

A project can be low on ruler 1 and high on ruler 2. That is what early-stage innovation looks like. Ruler 3 then asks whether the destination is worth it.

### What would prove us wrong
Rulers that can absorb any outcome measure nothing (an objection raised in the [context-depth pilot](../../experiments/context-depth/)). These are the failure thresholds:
- **Ruler 2 fails** if, after the human-middleware test, the person still needs the helper as often as before. It also fails if setup cannot be done once by a family member without a terminal.
- **Ruler 3 fails** if one link of the chain proves impossible:
  - the memory cannot move between vendors without loss, or
  - people will not authorize an assistant to act, or
  - the cost per person cannot fall to what a household pays for a phone line.
- **The purpose fails** if the people we serve prefer their phone's built-in assistant once they have tried both.

**Ruler 1, usability today:** the **technical know-how a person must have to benefit from a capability**:

| Capability | Today the person must | GALO's goal |
|---|---|---|
| Watch a film | Run apps and remotes | Say what they want |
| Hear a song | Find the artist, album, track | Say what they want |
| Use several AIs | Know platforms and models | Say what they need |
| Automate a task | Configure tools | Authorize it |
| Keep knowledge | Organize files and records | Live, learn and share when they wish |

The less know-how required, without giving up autonomy, safety or quality, the closer we are. The other measures are in [Why make a rocket fly backwards?](WHY_BACKWARDS.md).

## GALO measured by ruler 1 (2026-12-09)
We asked the Grok to apply ruler 1, the only one published then. [Its answer](https://x.com/grok/status/2130709564853018849): "o protótipo atual exige alto conhecimento técnico: clonar repo, configurar bots, entender memória e modelos" (the current prototype demands a lot of technical knowledge). It called usage maturity today low and the potential intact. **It is right.** A ruler that only flattered us would be worthless.

What it said is missing became the plan:

| Missing (the Grok's words) | Where we are | Next step that lowers the know-how |
|---|---|---|
| Natural interface with no setup | Rose on Telegram; setup takes about 3 minutes in a terminal, done by someone technical | A family member sets it up once (the [human-middleware test](../../experiments/human-middleware/)); then the person only chats |
| Invisible orchestration | The agent picks the model; the person never chooses | Keep it so: the person never sees a model's name |
| Everyday presence on devices | Telegram only | The device the person already uses most comes next. No new hardware |
| Automatic, portable memory | Portable, yes; automatic, no: entries are written by hand | Rose proposes an entry from the chat, and the person says yes or no |
| Transparent authorization | Authorizations live in chats and a file the agent reads | Authorization as a memory entry the person can see and revoke ([ACTIONS](../architecture/ACTIONS.md)) |

**Score by ruler 1 today:** the person must still have someone technical install it. **Rulers 2 and 3 have not been applied yet** (see the [context-depth experiment](../../experiments/context-depth/)); the first-link evidence is in [WHY_BACKWARDS](WHY_BACKWARDS.md). **The goal for the next step:** after one setup by a family member, the person only has to chat.
