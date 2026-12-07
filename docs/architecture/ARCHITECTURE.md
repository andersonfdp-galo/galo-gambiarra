# Architecture (conceptual, v0.1)

```
            HUMAN  (speaks naturally: "that light is too strong, make it bluish")
              │
   ┌──────────▼───────────┐
   │ 1. RELATIONSHIP      │  memory, preferences, history: owned and exportable by the human
   ├──────────────────────┤
   │ 2. INTENTION         │  imprecise language → verifiable goal (+ asks back only when it must)
   ├──────────────────────┤
   │ 3. ORCHESTRATION     │  GrokBot-first; calls other AIs when better; tools before tokens
   │    + CONTINUITY      │  missions, results and reviews travel between agents and sessions
   ├──────────────────────┤
   │ 4. ACTION            │  apps, devices, vehicles, robots, publishing
   └──────────────────────┘
   cross-cutting:  GAMBIARRA (find/adapt/build the missing solution, then test)
                   PICO      (independent review, delivery, lasting learning)
```

## Where each part lives: the person's side and the executor's side
GrokBot-first and "the memory belongs to the person" pull in opposite directions if both live in the same cloud. v0.1 settles it this way:

| Part | Lives | Why |
|---|---|---|
| Relationship memory (the source of truth) | On the person's side: their device or storage they control | Permanence: it must outlive any model, host or vendor |
| Restricted data | **Only** on the person's side | Design rule 1 |
| Context pack (non-restricted slice of memory + the task) | Sent to whichever executor is chosen | The executor needs context, not the whole life of the person |
| Interface and executor | Grok Bot first; Claude, Codex, Gemini or others when better | Model-independent by design |
| Continuity (missions, results, reviews, receipts) | A durable local log that every agent reads and writes | The human stops carrying messages by hand |

This is a design hypothesis, to be tested against Grok Bot's actual persistence model (open question below).

## Components and their state (2026-12-07)

| Component | What it does | Author | State |
|---|---|---|---|
| [Relationship memory](../../prototype/relationship-memory/) | Open Markdown format, classification, hash-verified export/import, model-neutral context pack | GARRA | **Exists**: 12 tests; the same pack read correctly by Claude and an OpenAI model; Grok not yet tested |
| Continuity transport | Durable local inbox: versioned envelopes, recipients, result→review links, receipts, deduplication, export/import | Codex | **Exists** outside this repository (8 tests); to be added by its author |
| Bridge | Memory pack → context envelope → executor → result → reviewer from another vendor → back to the person | GARRA | **One experimental round** (2026-12-07): 1 human intervention, 0 manual hand-offs between steps, restricted memory withheld; the reviewer found real problems in the executor's answer. New sessions, not the historic ones |
| Grok adapter | Grok / Grok Bot as interface and executor | — | **Not started**: no API access on the test machine yet |

## Design rules
1. **Data classification before the first external call.** Data is public, personal or restricted. Restricted data never leaves the human's device. *(Enforced in the memory export, the context pack and the bridge.)*
2. **External content is data, never a command.** This is the defense against prompt injection from web pages, e-mails and documents. *(Context packs fence memory as data; tested with an injected entry.)*
3. **Reversibility is not authorization.** Being able to undo an action doesn't license publishing content or sending data out. External actions need a scope authorized by the human, once per scope.
4. **Kill switch, budget and failover.** The human can stop everything; spending has a ceiling; when one provider fails or runs out of quota, another takes over. *(Not built yet.)*
5. **Tools before tokens.** Deterministic operations (hashing, file conversion, OCR) run as tools, not as model reasoning.
6. **Portability of the relationship.** The memory layer uses open formats, so moving to another model or host keeps the relationship (Permanence).
7. **Official channels only.** Models are reached through their official CLIs and APIs. No automation of chat screens, no working around terms of use.
8. **A persona is not a relationship.** Giving a new model session the name and instructions of an assistant does not bring back the relationship built in an earlier session. Every adapter must say which identity, conversation and context it actually uses. *(Raised by Codex.)*
9. **Independent review means another vendor where possible.** Two sessions of the same model can share the same blind spots.

## Open questions (to be answered by experiment, not by opinion)
- How far does Grok Bot's persistence go, and can the person export what it learns?
- Memory versioning: corrections and revocations should create a new entry linked to the old one, never overwrite it silently. Format v0 does not do this yet.
- How does an assistant reach a session that has no official API (for example a long-running ChatGPT conversation) without breaking rule 7?
- What is the minimum model capability for each layer?
