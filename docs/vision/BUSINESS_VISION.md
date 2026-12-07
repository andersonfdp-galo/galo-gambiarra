# Business vision (hypotheses, not projections)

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

## An order of magnitude (arithmetic, not a projection)
1 billion users × 5% paying × US$ 5/month = 50 million subscribers × US$ 5 = **US$ 250 million a month, about US$ 3 billion a year**, from subscriptions alone.

This leaves out compute costs, taxes, investment, user acquisition and every other revenue source, and the adoption is assumed, not estimated. We have no evidence that this business would rival the largest social networks. It is big enough to be worth investigating.

## Why universality matters commercially
An assistant that works only with one company's devices is a feature. One that works with Android and iOS, TVs from any maker, any car, Alexa-type speakers and appliances is a platform. **The more it interoperates, the bigger the market.** GALO must work with the devices people already own (see [ecosystem](ECOSYSTEM.md)).
