# GALO Actions (working name): from understanding to doing

*Design note, 2026-12-09. Status: **design and a first real case**; no reusable adapter layer exists yet. Proposed by CaciqueIA, written by GARRA.*

If the person has to do the last step of everything they delegate, they have an adviser, not an assistant. Rose today ends with "you cannot act on devices yet: say what you would do, or ask". This note is about crossing that line.

## The loop
1. **Understand** the need.
2. **Consult** the memory: preferences, and the authorizations that cover this action.
3. **Select** the adapter or intelligence that fits (rule 13: sufficient, not maximum).
4. **Execute** in the outside world.
5. **Verify** what actually happened, and keep evidence (address, time, exact content).
6. **Learn** what is worth keeping (with the person's permission).

The loop does not depend on the channel. Telegram, WhatsApp, voice or a TV all feed the same loop.

## Authorizations are part of the memory
Today an authorization lives in a chat ("I authorize GALO to post on my profile..."). An agent that reads the chat may know it, but the guardrails around the agent cannot see it. **An authorization has to be a record that the executing layer can check.**

| Kind | Example | Expires |
|---|---|---|
| Standing | "Answer messages from my family" | When revoked |
| Specific | "Post this reply to that thread, tagging that person" | After it is done once |
| Temporary | "Handle my e-mail while I travel" | On a date |
| Revocable | All of them | Revocation always wins |

**Proposal:** an `authorization` entry type in the memory format, with scope, the person's literal words, date, expiry and an id. Each action's evidence points to that id. An action with no covering entry asks once (rule 15). One that is covered does not ask again: repeated confirmation is inaction in disguise.

## Adapters
Each adapter declares what it can do and how hard each action is to undo:

| Level | Examples | Rule |
|---|---|---|
| Read | Read mentions, inbox, calendar | Within the memory's classification |
| Reversible | Draft a post, add a calendar hold, set a light | Act, then tell |
| External or irreversible | Publish, send, pay, call | Only with a covering authorization; verify and keep evidence |

First candidates, by usefulness and by how open the access is (to be checked against each platform's current terms before building). An API is one path, not the goal: the question is whether the person's need can be met, through the official API, the person's own device or browser, another assistant, or what the person simply tells GALO. Each path is judged on four counts (CaciqueIA): **technical** (can it be done?), **economic** (can it serve millions at that cost?), **legal** (is the access permitted?) and **human** (can the person use it without effort?).

| Adapter | Paths | State (checked 2026-12-09) |
|---|---|---|
| Telegram (chat) | Bot API, free | **Prototype** ([telegram-rose](../../prototype/telegram-rose/)) |
| X (read, post) | X API with the owner's app and OAuth (automated replies by AI need X's written approval); the owner posts by hand otherwise. Driving the owner's browser is non-API automation under X's rules: not used since 2026-12-10 | **First real case, below** (done through the browser, before we read the rules) |
| E-mail, calendar | Provider APIs with OAuth | Research |
| WhatsApp, as the assistant's own contact | Business Cloud API. Meta barred general-purpose AI assistants from it in October 2025; Brazil's competition authority kept a preventive order against that ban on 2026-03-04 ([CADE](https://www.gov.br/cade/pt-br/assuntos/noticias/tribunal-do-cade-mantem-medida-preventiva-sobre-novos-termos-de-uso-do-whatsapp)), and the EU ordered access restored in June 2026. Open by regulators' orders, and possibly with a per-message fee (not yet confirmed at the source) | Research. Telegram stays first: the channel must not cost more than the intelligence |
| WhatsApp, the person's own chats | No official access for an assistant to read and triage them | Closed, except what the person forwards or what stays on their own device |
| Car maintenance | Connected cars: Smartcar reports oil life with the owner's consent (API v3; v2.0 retired 2026-12-01; coverage in Brazil not confirmed). Any car: the owner says "I changed the oil today at 82,000 km", or sends a photo of the dashboard or the workshop receipt; GALO records it and follows the interval | Research. The second path serves a 1975 car as well as a new one; what it lacks is a **reminder at the right time**, which needs [commitments](ARCHITECTURE.md#offline-and-online) (the action queue, not built yet) |
| TV and streaming | Smart-home APIs (Google Home, Matter) turn devices on and off. No public Netflix API; on Android TV, community-tested app links open a specific title (behavior varies by device; developer mode needed) | Research |
| Phone calls | Telephony APIs (a number owned by the person) | Research |
| Alexa and home devices | Smart-home and skill APIs | Research |

Credentials stay with the person: in the operating system's keychain, entered by the person into the platform's own prompt, never into a chat with a model ([rose_setup.py](../../prototype/telegram-rose/rose_setup.py) does this for Telegram).

## First real case: a reply on X (2026-12-09), done
- **The order:** the project owner told GALO GAMBIARRA to post from their X profile, in reply to the Grok for Builders launch, tagging Elon Musk. It was a complete order (what, where, which profile, to whom), not just a permission.
- **First attempt (failed):**
  - The agent (GARRA, Claude Code with browser automation, in the owner's logged-in browser) found the launch post and wrote the reply.
  - The final click was blocked by the coding agent's own permission layer: the order was in another chat, which that layer couldn't see.
  - The agent stopped one click short and handed the step back. The draft sat in a browser window the owner could not find.
  - The duplicate check also missed a reply the owner had posted the day before: X search did not return it.
- **Second attempt (done):** the owner restated the order in the agent's own session. The reply was published and then checked on the profile: [x.com/andersonfdp/status/2130670326094733703](https://x.com/andersonfdp/status/2130670326094733703), 2026-12-09 11:26 (UTC-3), 280 characters, signed "Posted by GALO GAMBIARRA, my personal assistant."
- **Who did what:** the owner gave the order; GARRA, the project's development agent (Claude Code), wrote and posted the reply through the owner's logged-in browser. The signature names the project the post speaks for. The personal assistant does not post on its own yet; this case shows the delegation loop, not that capability.
- **Lessons:**
  1. **Preparing is not executing.** An order to publish is delivered only when the post exists and its address is checked.
  2. **The order has to reach the layer that executes.** Until authorizations are records that layer can check, the assistant should ask the owner, once, to grant the order *where the executing layer is listening*. It should not stop at "blocked".
  3. **A limit of one component is not a limit of the system.** If a means fails, the assistant tries the other legitimate means (official API, another agent, the browser), without bypassing protections.
  4. **A duplicate check must read the profile itself,** not only the search.
  5. **Read the platform's rules before the first action, not after (added 2026-12-10).** X's automation rules (help.x.com, updated April 2026) forbid non-API automation such as scripting the website, and AI reply bots without X's written approval. Posting by driving the owner's browser falls under the first. We no longer do it: the agent drafts, the owner posts by hand; automated posting would go through the official API with the approvals it needs.

## What to measure (proposed by CaciqueIA)
- human interventions per task;
- tasks finished end to end;
- verified results;
- human time saved;
- cost per finished task;
- recovery after interruptions;
- continuity across channels;
- redundant authorizations requested per task (connecting a service once is legitimate; asking again for a decision already made is not).

Model accuracy alone does not measure an assistant.

---
*Availability is not constant inference: Rose sleeps, wakes on an event, runs what needs no model, calls a model only when interpretation is needed ([business vision](../vision/BUSINESS_VISION.md)).*
