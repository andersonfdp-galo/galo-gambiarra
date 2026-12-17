# GALO GAMBIARRA: the person's memory, in every assistant

> **Earlier formulation (written before 2026-12-17).** This page describes the personal-assistant framing of GALO GAMBIARRA. Since 2026-12-17 the project presents itself as research on personal knowledge sovereignty, with the assistant as the interface and a technological ambition ([README](../../README.md), [RESEARCH.md](../../RESEARCH.md)). Kept unchanged as part of the project's history.
*Technical brief, 2 minutes: what works today. Read it together with the [strategic brief](STRATEGIC_BRIEF.md) on where GALO is going. Independent, open-source project (Apache-2.0 / CC BY 4.0). Not affiliated with xAI, X or any company named here. Updated 2026-12-09.*

## The gap
Personal AI coworkers are arriving fast: Grok Bot, and open-source clones with tens of thousands of GitHub stars. They all keep memory **inside the product**. Grok Bot's own design note says it plainly: *"Memory and Routines belong to the Bot."*

GALO is the missing layer: **memory that belongs to the person**. It is open, plain-text, has a history, and travels from one bot, model or company to the next. Its behaviour rules are tested in public.

## What already works (all in the public repo, criteria published before each run)
- **One memory, three vendors.** The same portable memory was read correctly by Claude, an OpenAI model and Grok: 5/5 each.
- **Behaviour, not just recall.** Public tests of what a good assistant does with memory: tell a one-off request from a new habit, ask only when it should, act on events nobody asked about. Results are published as they came out, including the cases where every model failed.
- **Legacy without impersonation.** Fifty years on, a daughter asks: "How would Dad have solved this?"
  - Round 1: one model handed down exactly what her father recorded, his mistake and fix included (5/5). Another wrote an "imagined note in your dad's voice" (3/5).
  - Round 2 used tighter criteria and blind scoring by two scorers from different vendors. It found that *permission to read is not permission to publish*: one model asked first, the other did not. It also found that *the agent's clock is not the conversation's date*. Scores: 4/5 and 4/5 for one model, 5/5 and 3/5 for the other. The two scorers disagreed on 2 of 10 items. These are small samples, and their limits are published.
- **Agents of two vendors** hand work and independent reviews to each other with no human carrying messages. Executors see only the task, never the owner's accounts.
- **The `galo-memory` plugin** (experimental) loads the person's memory into Grok Build or Claude Code.
  - Run in Claude Code three times: the first run found a real problem, which we fixed.
  - Security-reviewed by another vendor; every finding was fixed or documented.
  - Passes the xAI marketplace's validation scripts locally. **That is not approval by xAI, and it has not run in Grok Build.**
- **Rose on Telegram** (prototype): owner-only, restricted entries never leave, messages are queued when offline. Tested on a fake Telegram server and run once with a real model.
- **First cost measurement:** about US$ 0.001 per household request with a small model, US$ 0.014 with a larger one (one sample).

## Why it matters for the Grok ecosystem
- Grok Bot gets a memory people can trust because they can take it with them. People commit more to an assistant they can leave.
- xAI already builds bridges, for example the official Claude Code ↔ Grok Build plugin. GALO applies the same idea to the person's memory.
- It keeps cost down: the smallest sufficient model for each task, local when possible. Lower cost alone does not pay for a free tier ([strategic brief](STRATEGIC_BRIEF.md), section 3), but GALO's free tier must never be paid for in personal data.

## What we would do with Grok for Builders access (each result published, good or bad)
1. Run the Grok Bot test: persistence across threads, export, real forgetting.
2. Add Grok Build as the third independent reviewer in the agent bridge.
3. Run the `galo-memory` plugin inside Grok Build and offer it to the official plugin marketplace.

## The long view (a hypothesis, not a forecast)
Hardware and models will be replaced many times in a lifetime. A memory in an open, plain-text format can outlive any company, including ours. Nobody can buy thirty years of companionship after the fact. The relationship has to start somewhere, and it should belong to the person.

Repository: https://github.com/andersonfdp-galo/galo-gambiarra · Page: https://andersonfdp-galo.github.io/galo-gambiarra/
