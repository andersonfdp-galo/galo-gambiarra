# GALO GAMBIARRA: From Artificial Intelligence to Lifelong Human Assistance

> **Earlier formulation (written before 2026-12-17).** This page describes the personal-assistant framing of GALO GAMBIARRA. Since 2026-12-17 the project presents itself as research on personal knowledge sovereignty, with the assistant as the interface and a technological ambition ([README](../../README.md), [RESEARCH.md](../../RESEARCH.md)). Kept unchanged as part of the project's history.
*Strategic brief: where GALO is going. Read it together with the [technical brief](TECHNICAL_BRIEF.md) on what works today. Independent, open-source project, not affiliated with xAI, X or any company named here. Each claim is marked* **[works today]**, **[being built]** *or* **[vision]**.

## 1. The opportunity
The industry is building ever more intelligent machines. Many people never read a manual, set up an agent or write a prompt, and the capability stops there. In our own families we see a relative who can't find a channel on a smart TV, or a voice assistant that fails unless it hears the exact phrase.

The next step is not one more smarter model. It is **an assistant that stands between a person and every intelligence, for life**: it knows the person, takes initiative within what it is allowed to do, and uses whichever model, device or service fits the need. We call it GALO. The Jetsons called her Rosie. **[vision]**

## 2. Reaching everyone with what they already own
Phone, TV, messaging apps, the car, the speaker in the kitchen. The assistant shows up through whatever is at hand, from any maker. Nobody needs new hardware to start. **[vision]**
- A memory that any model reads the same way is the first piece, and it already works with three vendors' models, Grok included. **[works today]**
- A plugin brings that memory into Grok Build and Claude Code. **[being built, experimental]** It passes the xAI marketplace's own validation scripts when run locally. That is not approval by xAI, and the plugin has not run in Grok Build yet.
- Rose on Telegram: the assistant in an ordinary chat app, for someone who never opens a terminal. **[prototype, tested on a fake Telegram server]**

## 3. Free, and sustainable
Gmail reached the world by giving away what was scarce. GALO's free tier must never be paid for with personal data.
- **Lower the cost.** Use the smallest model that is enough. Our first measurement: about US$ 0.001 per household request with a small model, against US$ 0.014 with a larger one. **[works today, one sample]**
- **Don't start the engine when it isn't needed.** A known routine, a stored preference, a reminder or simple arithmetic may need no paid model call at all. **[research]**
- **Pay for the rest.** Even the small model costs a fortune at a billion people. Free must be financed by paid capability, services, licensing to device makers and hardware. **[open question]**

## 4. Real-world knowledge, by choice (Reality Honey)
Social networks see what people choose to publish. A lifelong assistant sees how people actually solve problems: what they try, what fails, what they fix.
- **That experience belongs to the person.** Lessons that people **choose** to share, without their identities, could become knowledge that no amount of money can buy. **[research hypothesis]**
- **The honey belongs to the hive. The hive may choose to share it.**

## 5. Permanence
- Hardware gets replaced, models get replaced, companies change.
- The memory is open plain text with a history, so it can outlive any vendor, including us. **[works today: format and tests]**
- It follows the person through life changes: a one-off request is not a new habit, and a routine is not an order. **[tested in public: models from three vendors, failures included]**

## 6. Human legacy
Fifty years from now, a daughter asks: "How would Dad have solved this?" The assistant hands down what he actually recorded, his mistake and his fix included, and never puts new words in his mouth.
- We tested this boundary on two vendors' models, with blind scoring. One model wrote an "imagined note" in a late father's voice. That is why the rule is now explicit. **[tested, early]**
- Nobody can buy thirty years of companionship after the fact. It has to start somewhere.

## 7. Why the Grok ecosystem
- Grok Bot already gives agents persistence, a computer of their own and routines. Its own design note says "Memory and Routines belong to the Bot." GALO adds memory that belongs to the person and travels with them.
- xAI already builds bridges, for example the official Claude Code ↔ Grok Build plugin. Interoperability is how it already works.
- Grok in cars, Starlink where nothing else reaches, Optimus at home: the layer that ties them to each person is still missing. **[vision]**

## 8. What exists, and what comes next
**Works today:** portable memory that three vendors' models read, Grok included; public behaviour tests (exceptions, asking, events, legacy); agents of two vendors exchanging work and reviews. **Experimental:** the galo-memory plugin, reviewed by another vendor, which passes the marketplace's validation scripts locally (not an endorsement, and not yet run in Grok Build); Rose on Telegram, tested on a fake server.

**Next, in public, good or bad:**
1. Grok Bot test: persistence, export, real forgetting.
2. Grok Build as a third independent reviewer.
3. Rose on a real Telegram account, used by someone who never installs anything.
4. Offline continuity.

We are not asking for partnership. We are asking for access, so we can show the next step working.

Repository: https://github.com/andersonfdp-galo/galo-gambiarra
