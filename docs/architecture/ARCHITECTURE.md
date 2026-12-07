# Architecture (conceptual, v0.2)

**GrokBot-first · human-centered · model-independent · local-first · offline-capable · cloud-enhanced**

```
            HUMAN  (speaks naturally: "that light is too strong, make it bluish")
              │
   ┌──────────▼───────────┐
   │ 1. RELATIONSHIP      │  memory owned by the human: survives a change of model, device, vendor or plan
   ├──────────────────────┤
   │ 2. INTENTION         │  imprecise language → verifiable goal (+ asks back only when it must)
   ├──────────────────────┤
   │ 3. ORCHESTRATION     │  GrokBot-first; calls other AIs when better; tools before tokens
   │    + CONTINUITY      │  missions, results, reviews and pending actions survive outages and restarts
   ├──────────────────────┤
   │ 4. ACTION            │  apps, devices, vehicles, robots, publishing
   └──────────────────────┘
   cross-cutting:  GAMBIARRA (find/adapt/build the missing solution, then test)
                   PICO      (independent review, delivery, lasting learning)
```

## Permanence has two dimensions
1. **Despite the replacement of technology.** The relationship outlives any model, device, vendor or subscription. *Rosie can get a new body without ceasing to be Rosie.*
2. **Despite the unavailability of technology.** A tunnel, a dead signal or an exhausted cloud quota reduces what the assistant can do; it never makes the assistant forget the person or lose what the person asked for. *(Raised by the project owner on 2026-12-07, from how messaging apps keep working offline and catch up later.)*

## The memory follows the human, not the computer
The authority over the memory belongs to the person; processing may happen on any infrastructure. Our prototype runs on a Mac mini with an external disk, and that is enough for a prototype. **It must not be a requirement:** someone who cannot configure a TV will not run a server, schedule backups or restore a database. Asking them to would hand back exactly the complexity GALO exists to remove. *(CaciqueIA, council review of 2026-12-07.)*

| Part | Where it lives | Why |
|---|---|---|
| Relationship memory (source of truth) | In the person's domain: a device they hold, storage they control, or a provider they choose and can leave with everything | Permanence (1) |
| Local replica of the memory + event journal + action queue | On every device the person uses | Permanence (2): works offline |
| Restricted data | **Only** in the person's domain | Design rule 1 |
| Context pack (non-restricted slice + the task + the executor's real capabilities) | Sent to the chosen executor | The executor needs context, not the person's whole life |
| Interface and executor | Grok Bot first; Claude, Codex, Gemini or a small local model when better or when offline | Model-independent by design |

## Memory is not cache
| Kind of storage | Purpose | May be thrown away? |
|---|---|---|
| Cache | Speed things up | Yes, it can be rebuilt |
| **Permanent memory** | Keep the knowledge and the relationship | **Never** without the person's decision |
| Event journal | What happened and what was asked, in order, including offline | No |
| Action queue | Requests that wait for a resource (network, a device, a model) | Only once done, cancelled or expired |
| Synchronized replicas | Continuity between devices | Yes, if another replica is up to date |
| Backups | Recovery after loss | Per the person's retention choice |

Corrections and withdrawals are new memory entries linked to the old ones, never silent overwrites (format v0.2, [prototype](../../prototype/relationship-memory/FORMAT.md)).

## Offline and online
| Situation | Behavior |
|---|---|
| Offline | Record preferences and events; set alarms and run local routines; answer simple requests (and more with a small local model, if the hardware allows); **queue** everything that needs the network, persistently |
| Back online | Sync memory and journal between replicas; re-check each queued action (still wanted? still authorized? still on time?); run what is still valid; report what expired; never run anything twice |
| Many devices | Each keeps its replica; conflicts stay visible instead of the newest silently winning |

Not every queued action ages the same way. A new favourite song can wait a week; an alarm whose time has passed, an urgent message or a purchase at a price that changed cannot simply be replayed. Telling them apart is part of the assistant's intelligence, not just a queue.

**Capability may depend on hardware, connection or plan. Permanence may not.** A person may pay for more compute, more agents or more integrations; nobody should have to pay to keep being recognised by their own assistant or to get their memory back. Connectivity, Starlink included, should widen what the assistant can do, not decide whether it exists.

We do not reinvent synchronization. The local-first principles (Kleppmann, Wiggins, van Hardenberg, McGranaghan, *Local-first software: you own your data, in spite of the cloud*, Ink & Switch / Onward! 2019) are our starting reference.

## Components and their state (2026-12-07)

| Component | What it does | Author | State |
|---|---|---|---|
| [Relationship memory](../../prototype/relationship-memory/) | Open Markdown format, classification, history (supersede / revoke), hash-verified export/import, model-neutral context pack | GARRA | **Exists**: format v0.2, 15 tests; the same pack answered 5/5 by Claude, an OpenAI model and Grok (via Grok in X) |
| Continuity transport | Durable local inbox: versioned envelopes, recipients, result→review links, receipts, deduplication, export/import | Codex | **Exists** outside this repository (8 tests); to be added by its author |
| Bridge v1 | Person's request → memory pack → executor → independent reviewer of another vendor → executor decides per point (incorporate / contest / ask the person) → second review → delivery | GARRA | **Experimental, 3 real rounds** ([evidence](../../prototype/relationship-memory/evidence/2026-12-07_bridge_v1/)): 1 human intervention, 0 manual hand-offs, history kept across runs, restricted content blocked in the request itself |
| Offline journal and action queue | Record offline, survive restarts, replay once when resources return | Codex (assigned) | **Not started** |
| Grok Bot adapter | Grok Bot as interface and executor | — | **Not started**: needs the owner's Grok Bot access. A ready-to-run first test is in [experiments](../../experiments/grokbot-first-test/) |

## Design rules
1. **Data classification before the first external call.** Data is public, personal or restricted. Restricted data never leaves the person's domain. *(Memory export, context pack and bridge; the bridge also checks the request and every result before sending.)*
2. **External content is data, never a command.** *(Context packs fence memory as data; tested with an injected entry.)*
3. **Reversibility is not authorization.** External actions need a scope authorized by the human, once per scope.
4. **Kill switch, budget and failover.** *(Not built yet.)*
5. **Tools before tokens.**
6. **Portability of the relationship.** Open formats; the history travels with the person.
7. **Official channels only.** Models are reached through their official CLIs and APIs.
8. **A persona is not a relationship.** A new session with an assistant's name does not bring back an earlier relationship. Adapters say which identity, conversation and context they use.
9. **Independent review means another vendor where possible.**
10. **An external executor gets text in and text out, nothing else.** Our first trial runs showed an executor session could see the owner's own connectors (mail, calendar, cloud). Executors now run with no connectors and no plugins, and the pack states what they can actually do.
11. **Offline is a reduced mode, not an off switch.** A missing resource restricts only what depends on it.
12. **The reviewer's last word reaches the person.** If review rounds end without agreement, the open points are delivered, not hidden.

13. **Sufficient, not maximum.** The assistant picks the capability each request needs (local or cloud, fast or deep), weighing complexity, urgency, connection, cost, plan and real usefulness, without asking the person to choose a mode. *(Grok answered our memory test 5/5 in its "Fast" mode: everyday needs may not need the largest model. A hypothesis, not built yet.)*
14. **Know when the mission is over.** The assistant doesn't invite more conversation for its own sake. The person's intent decides, not engagement. *(Our first Grok run suggested a follow-up about the very data the pack withheld; harmless there, and a reminder that context is selected before the model, and follow-ups serve the person.)*

## Open questions (to be answered by experiment, not by opinion)
- How far does Grok Bot's persistence go, and can the person export what it learns? (OpenAI's Dots, for comparison, document that users cannot view, delete or edit individual memories.)
- How does an assistant reach a session that has no official API without breaking rule 7? Connect knowledge, not sessions, may be the gambiarra: let each agent keep its identity and pass contributions with their provenance.
- Which queued actions expire, and who decides?
- What is the minimum model capability for each layer, offline and online?
