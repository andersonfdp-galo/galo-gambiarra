# Business vision (hypotheses, not projections)

> **Earlier formulation (written before 2026-12-17).** This page describes the personal-assistant framing of GALO GAMBIARRA. Since 2026-12-17 the project presents itself as research on personal knowledge sovereignty, with the assistant as the interface and a technological ambition ([README](../../README.md), [RESEARCH.md](../../RESEARCH.md)). Kept unchanged as part of the project's history.

**Everything here is a hypothesis to be investigated.** No company has agreed to anything, no revenue exists, and the numbers below are arithmetic, not forecasts.

## Two different markets
The AI race today is mostly a **model market**: who answers best. GALO points to a second market, the **relationship market**: who understands the person, goes with them through life, and connects them to the technology that helps them.

- The first is won by being the smartest.
- The second is won by being the most trusted and the most useful, every day, everywhere.

An assistant does not need to win every benchmark to win the second market. It can even call a competitor's model when that model is better, as GALO's own prototype already does. The industry already works this way: Reuters reported on 2026-12-02 that OpenAI's models will stay available inside Grok Build ([source](../../research/SOURCES.md)). **Using a competitor's intelligence doesn't stop you from earning the person's trust for the relationship, which stays theirs.**

## What a personal assistant could know, with permission

| A social network sees | A personal assistant could understand |
|---|---|
| Posts | Intentions |
| Likes | Preferences |
| Followers | The people who matter |
| Browsing history | Everyday context |
| Interest in products | Concrete needs |
| Time spent on screen | Human time saved |
| Engagement | Usefulness |
| Mostly digital | Digital and physical |

**This is why trust has to be the business model, not a constraint on it.** The more an assistant understands, the more damage a breach of trust would do. GALO's position:
- The person owns their memory, decides what is shared, and can take it all to another assistant (design rules 1 and 6).
- Revenue comes from **serving the person better**, not from selling what the assistant knows about them.
- Executors see only what the task needs. Our own trials found and fixed a case where they saw more ([rule 10](../architecture/ARCHITECTURE.md#design-rules)).
- **Capability may depend on the plan. Being recognised by your own assistant may not.**

## Possible revenue sources
| Source | What is paid for |
|---|---|
| Compute plans | Free, standard and premium tiers: more processing, more agents, better models. Never the memory itself |
| Marketplace | Third-party agents, tools and integrations (Grok Bot already has a [template marketplace](https://grok.com/marketplace)) |
| Licensing | Integration by makers of phones, cars, TVs and appliances |
| Infrastructure | Sync, storage, connectivity (including where only satellite reaches) |
| Transactions asked for by the person | Services and purchases the person requests, with transparent fees |
| Organizations | Specialized assistants for companies and their teams |

## Free, without paying in personal data
Google reached billions partly by giving away what was scarce (1 GB of mail when inboxes held a few megabytes). That precedent of distribution matters. We do not copy its business model: **using GALO free must never require handing over personal data.** Three questions, kept apart because one answer does not solve the others:

| Question | Direction | State |
|---|---|---|
| How to lower the cost? | First, no paid model call when none is needed (a known routine, a stored preference, a reminder). Then the smallest sufficient model (rule 13), local processing, offline | First measurement below |
| How to pay for the free tier? | Paid capability tiers, services, licensing, hardware, partnerships | **Open.** Lower cost alone does not pay for it |
| How to create shared knowledge? | **Reality Honey:** the person decides what to share. Contribution is separate from the service, explicit and revocable, and lessons travel without identities | Research hypothesis |

*The honey belongs to the hive. The hive may choose to share it.*

**First cost measurement (2026-12-09, one sample, list prices reported by the CLI):** the same household request with the same memory cost about **US$ 0.001** with a small model and **US$ 0.014** with a larger one. Both answered correctly; only the larger one also checked back with the person. At 30 requests a day, that is roughly US$ 1 versus US$ 13 per person per month. At a billion people, even the small model is close to US$ 1 billion a month. **The small model lowers the cost. It does not pay for the trip.**

## An order of magnitude (arithmetic, not a projection)
1 billion users × 5% paying × US$ 5/month = 50 million subscribers × US$ 5 = **US$ 250 million a month, about US$ 3 billion a year**, from subscriptions alone.

This leaves out compute costs, taxes, investment, user acquisition and every other revenue source, and the adoption is assumed, not estimated. We have no evidence that this business would rival the largest social networks. It is big enough to be worth investigating.

## Why universality matters commercially
An assistant that works only with one company's devices is a feature. One that works with Android and iOS, TVs from any maker, any car, Alexa-type speakers and appliances is a platform. **The more it interoperates, the bigger the market.** GALO must work with the devices people already own (see [ecosystem](ECOSYSTEM.md)).
