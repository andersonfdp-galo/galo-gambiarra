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

First candidates, by usefulness and by how open the official access is (to be checked against each platform's current terms before building):

| Adapter | Official path | State |
|---|---|---|
| Telegram (chat) | Bot API | **Prototype** ([telegram-rose](../../prototype/telegram-rose/)) |
| X (read, post) | X API with the owner's app and OAuth; or the owner's own logged-in browser | **First real case, below** |
| E-mail, calendar | Provider APIs with OAuth | Research |
| WhatsApp | Business Cloud API (business accounts); personal accounts have no official bot access | Research |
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
- **Lessons:**
  1. **Preparing is not executing.** An order to publish is delivered only when the post exists and its address is checked.
  2. **The order has to reach the layer that executes.** Until authorizations are records that layer can check, the assistant should ask the owner, once, to grant the order *where the executing layer is listening*. It should not stop at "blocked".
  3. **A limit of one component is not a limit of the system.** If a means fails, the assistant tries the other legitimate means (official API, another agent, the browser), without bypassing protections.
  4. **A duplicate check must read the profile itself,** not only the search.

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
