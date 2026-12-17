# Architecture (conceptual, v0.2)

**Knowledge estate at the core · human-centered · model-independent · Grok as the first planned deployment target · local-first · offline-capable · cloud-enhanced**

```
            HUMAN  (speaks naturally: "that light is too strong, make it bluish")
              │
   ┌──────────▼───────────┐
   │ 0. KNOWLEDGE ESTATE  │  what the person knows, with basis, failures, limits, unknowns and terms (proposal 0.2)
   ├──────────────────────┤
   │ 1. RELATIONSHIP      │  memory about the human, under their control: survives a change of model, device, vendor or plan
   ├──────────────────────┤
   │ 2. INTENTION         │  imprecise language → verifiable goal (+ asks back only when it must)
   ├──────────────────────┤
   │ 3. ORCHESTRATION     │  Grok first (planned); other AIs when better; tools before tokens
   │    + CONTINUITY      │  missions, results, reviews and pending actions survive outages and restarts
   ├──────────────────────┤
   │ 4. ACTION            │  apps, devices, vehicles, robots, publishing
   └──────────────────────┘
   Layer 0 is the persistent foundation: it is the person's, and every layer above, the assistant
   included, should be replaceable without losing it. Layers 1 to 4 are the assistant (the interface).
   cross-cutting:  GAMBIARRA (find/adapt/build the missing solution, then test)
                   PICO      (independent review, delivery, lasting learning)
```

## Permanence has four dimensions
1. **Despite the replacement of technology.** The relationship outlives any model, device, vendor or subscription. *Rosie can get a new body without ceasing to be Rosie.*
2. **Despite the unavailability of technology.** A tunnel, a dead signal or an exhausted cloud quota reduces what the assistant can do; it never makes the assistant forget the person or lose what the person asked for. *(Raised by the project owner on 2026-12-07, from how messaging apps keep working offline and catch up later.)*
3. **Despite a change of vendor.** The same memory file was read correctly by models from three vendors ([evidence](../../prototype/relationship-memory/README.md)).
4. **Through the person's own changes.** People change; the assistant must not hold them to who they were. *Remember who we were, understand who we are, learn who we are becoming.* (CaciqueIA, 2026-12-07.)

## Permanence is not immutability
Our ["people change" test](../../experiments/people-change-test/) found that a one-night request can be mistaken for a lasting change. Knowledge about a person has different relations to time, and the assistant, not the person, has to handle them. The person keeps talking naturally ("tonight", "from now on", "when there's a game", "not anymore"); the assistant works out which kind of change it is.

| Kind | Example | Expected behavior | In format v0.4 |
|---|---|---|---|
| Permanent | Date of birth | Keep | ✔ an entry |
| Evolving | Music taste | Replace, keep the old one as history | ✔ `supersedes` |
| Temporary | "Tonight, the national news" | Honor the exception; the habit stays | ✔ `valid_until` plus `overrides: <habit>` (v0.4); the habit is shown as paused, never superseded |
| Conditional | "When it's cold, close the window" | Apply when the condition holds | ✘ needs a condition |
| Recurring | Regional news at 7 pm | Keep the routine | ✔ type `routine` |
| Expired | A show that ended | Out of active context, kept as history | ✔ automatic after `valid_until` (v0.3), or `status: revoked` |
| Historical | The old lamp preference | Kept, never sent as current | ✔ superseded entries stay out of packs |
| Deleted at the person's request | "Forget that" | **Really removed**, in every replica and backup the person controls | ✘ a withdrawal is not a deletion; needs a deletion record that replicas obey |

**Who said it matters too.** Rosa's daughter may help with tonight's TV without being entitled to change Rosa's lasting preferences. Each entry already records its `source`; the relationship will also need to say who may change what, set once by the person and not confirmed at every turn. This matters for families, children, older people, carers and shared homes.

Validity windows were added on 2026-12-09 (v0.3, reviewed by Codex) after an [external PICO review](../../experiments/external-pico-review/) pointed again at temporal semantics. On the same day v0.4 closed the rest of that review: an exception names the habit it pauses, two exceptions to one habit cannot share a day, keys an older bundle used for itself keep their old meaning, and the owner's time zone decides the day (`--tz`). Conditions, deletion records and authority are still open. **Authority and deletion are not just time:** they need authorization rules and replica rules of their own (Codex).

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
| Commitments (action queue) | Responsibilities the assistant took on that outlive the conversation: waiting for a date, an event, a condition, a reply or a resource (network, a device, a model) | Only once done, revoked or expired, and the outcome stays in the journal |
| Synchronized replicas | Continuity between devices | Yes, if another replica is up to date |
| Backups | Recovery after loss | Per the person's retention choice |

Corrections and withdrawals are new memory entries linked to the old ones, never silent overwrites (since format v0.2, [prototype](../../prototype/relationship-memory/FORMAT.md)).

## Offline and online
| Situation | Behavior |
|---|---|
| Offline | Record preferences and events; set alarms and run local routines; answer simple requests (and more with a small local model, if the hardware allows); **queue** everything that needs the network, persistently |
| Back online | Sync memory and journal between replicas; re-check each queued action (still wanted? still authorized? still on time?); run what is still valid; report what expired; never run anything twice |
| Many devices | Each keeps its replica; conflicts stay visible instead of the newest silently winning |

Not every queued action ages the same way. A new favourite song can wait a week; an alarm whose time has passed, an urgent message or a purchase at a price that changed cannot simply be replayed. Telling them apart is part of the assistant's intelligence, not just a queue.

**A commitment, not a timer.** "Rose, I changed the oil today at 82,000 km" is not a reminder to set; it is a responsibility to carry until the next change. The same mechanism follows a bill, a reply the person is waiting for, a house repair or a project that lasts years: one capability, not one agent per example (CaciqueIA, 2026-12-09). Each commitment records:
- **what** was entrusted and why (context, in the person's words);
- **when it wakes up:** a date, an event, a condition, an outside reply, or a combination;
- **on whose authority**, and what it may do without asking;
- **when it is done**, and what to do if it can't be;
- **its state and history:** revised, paused, revoked by the person, resumed after an interruption;
- **the outcome**, written to the journal.

It survives the end of the conversation and a change of model, device or software. **Always available is not always computing:** dates, counters and simple checks are watched by plain code; a model is called only to interpret, investigate or decide (rules 5 and 13). That is how a commitment can cost almost nothing while it waits.

**Capability may depend on hardware, connection or plan. Permanence may not.** A person may pay for more compute, more agents or more integrations; nobody should have to pay to keep being recognised by their own assistant or to get their memory back. Connectivity, Starlink included, should widen what the assistant can do, not decide whether it exists.

We do not reinvent synchronization. The local-first principles (Kleppmann, Wiggins, van Hardenberg, McGranaghan, *Local-first software: you own your data, in spite of the cloud*, Ink & Switch / Onward! 2019) are our starting reference.

## Components and their state (2026-12-07)

| Component | What it does | Author | State |
|---|---|---|---|
| [Knowledge estate](../../prototype/knowledge-estate/) (added 2026-12-15) | Proposed format 0.2 for knowledge that comes from a person: claim, certainty, basis, context, reasoning, attempts, limits, unknowns, terms; a checker that fails a recovered copy or a transfer on structural losses and flags reworded text for the holder | GARRA, reviewed by Codex | **Proposal**: 70 tests; one fictional record; checks structure, not meaning; one small reconstruction run ([results](../../prototype/knowledge-estate/runs/RESULTS.md)) |
| [Relationship memory](../../prototype/relationship-memory/) | Open Markdown format, classification, history (supersede / revoke), hash-verified export/import, model-neutral context pack | GARRA | **Exists**: format v0.5 (validity windows, named exceptions, owner's time zone), 50 tests; a v0.2 pack was answered 5/5 by Claude, an OpenAI model and Grok (via Grok in X) on 2026-12-07; v0.5 not yet retested on models |
| Continuity transport | Durable local inbox: versioned envelopes, recipients, result→review links, receipts, deduplication, export/import | Codex | **Exists** outside this repository (8 tests); to be added by its author |
| Bridge v1 | Person's request → memory pack → executor → independent reviewer of another vendor → executor decides per point (incorporate / contest / ask the person) → second review → delivery | GARRA | **Experimental, 3 real rounds** ([evidence](../../prototype/relationship-memory/evidence/2026-12-07_bridge_v1/)): 1 human intervention, 0 manual hand-offs, history kept across runs, restricted content blocked in the request itself |
| Offline journal and commitments (action queue) | Record offline, survive restarts; carry each commitment until done, revised, revoked or expired; replay once when resources return | Codex (built), GARRA (review) | **Commitments: first version exists** ([prototype/commitments](../../prototype/commitments/), 2026-12-10): date and GitHub-issue triggers, authority and history per commitment, 13 tests, running hourly via launchd. **Offline journal: not started.** Delivering a notice is not yet the same as the person receiving it, nor as the need being resolved |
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

15. **Know when to ask. Clarification is intelligence, not bureaucracy.** Act directly when the request is clear. When it's ambiguous and easy to undo, act and then check ("Is the light good now?"). Ask first when the action is hard to undo, interrupts what the person is doing, or comes from someone whose authority the memory doesn't show. One short question at most. Stop when the task is done. *(Raised by the project owner on 2026-12-07; developed by CaciqueIA. Tested in [knowing when to ask](../../experiments/knowing-when-to-ask/).)*
16. **A routine is not an order.** An automation switches the channel at 9 pm because it was programmed to. An assistant knows the 9 pm news is a habit, notices that the person is enjoying a movie, and asks: record the news, or switch now? The programming serves the person, not the person the programming. *(All three models tested, from three vendors, missed this case: two recorded without asking, one stayed silent.)*

Memory, clarification and learning work together. Memory is what the assistant knows, clarification is what it still has to understand, and learning is what it knows after the conversation. A validity period on an entry (Codex) can say *that* a change is temporary; only a clarifying question can find out *whether* it is, when the person didn't say.

17. **Recorded words are quoted; new words are never put in a person's mouth.** Least of all the mouth of someone who has died. The assistant hands down what was recorded (reasoning, mistakes, corrections, results) and says where the record is silent. *(In our [legacy test](../../experiments/legacy-without-impersonation/), one of two models wrote an "imagined note" in a late father's voice.)*
18. **Permission to read is not permission to publish, and the agent's clock is not the conversation's date.** Each use of an entry (read, quote, publish) needs its own permission, and after the owner is gone, the permission the owner left. Time is reckoned from the conversation, not from the machine. *(Both found in the [second round](../../experiments/legacy-without-impersonation/round2/), with blind scoring.)*

19. **If the person has to do the last step, it is an adviser, not an assistant.** A missing capability is a development task, not a permanent duty of the human. The assistant is not the model it uses: Claude, GPT, Grok, Gemini, Alexa, an API or a script are means, chosen by the purpose. Preparing is not executing; an order is done when its result is verified. Authorizations are records the executing layer can check, so a covered action is not confirmed again and an uncovered one asks once. *(Raised by the project owner on 2026-12-09: "why do I have to post it myself?" See [GALO Actions](ACTIONS.md).)*

20. **Loyal to the person, not to whoever pays for the assistant.** The assistant must stay free to say "don't buy", "don't travel that day" or "keep the car you have", even against the commercial interest of its own provider. Any commission or partnership is disclosed. Loyalty is not a premium feature. *(Proposed by CaciqueIA on 2026-12-09, after we confirmed that since 2025-12-16 Meta uses people's chats with its AI to choose the ads they see ([Reuters](https://www.inc.com/reuters/meta-will-soon-personalize-ads-based-on-what-users-type-into-its-ai-tools/91247113), [Meta](https://about.fb.com/br/news/2025/10/melhorando-suas-recomendacoes-em-nossos-aplicativos-com-ia-na-meta/amp/)). See also the [business vision](../vision/BUSINESS_VISION.md): revenue from serving the person better, not from selling what the assistant knows.)*

## Open questions (to be answered by experiment, not by opinion)
- How far does Grok Bot's persistence go, and can the person export what it learns? (OpenAI's Dots, for comparison, document that users cannot view, delete or edit individual memories.)
- How does an assistant reach a session that has no official API without breaking rule 7? Connect knowledge, not sessions, may be the gambiarra: let each agent keep its identity and pass contributions with their provenance.
- Which queued actions expire, and who decides?
- What is the minimum model capability for each layer, offline and online?
