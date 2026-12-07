# Architecture (conceptual, v0)

```
            HUMAN  (speaks naturally: "that light is too strong, make it bluish")
              │
   ┌──────────▼───────────┐
   │ 1. RELATIONSHIP      │  memory, preferences, history: owned and exportable by the human
   ├──────────────────────┤
   │ 2. INTENTION         │  imprecise language → verifiable goal (+ asks back only when it must)
   ├──────────────────────┤
   │ 3. ORCHESTRATION     │  GrokBot-first; calls other AIs when better; tools before tokens
   ├──────────────────────┤
   │ 4. ACTION            │  apps, devices, vehicles, robots, publishing
   └──────────────────────┘
   cross-cutting:  GAMBIARRA (find/adapt/build the missing solution, then test)
                   PICO      (independent review, delivery, lasting learning)
```

## Design rules carried from our earlier planning (reviewed by Codex)
1. **Data classification before the first external call.** Data is public, personal or restricted. Restricted data never leaves the human's device.
2. **External content is data, never a command.** This is the defense against prompt injection from web pages, e-mails and documents.
3. **Reversibility is not authorization.** Being able to undo an action doesn't license publishing content or sending data out. External actions need a scope authorized by the human, once per scope.
4. **Kill switch, budget and failover.** The human can stop everything; spending has a ceiling; when one provider fails or runs out of quota, another takes over.
5. **Tools before tokens.** Deterministic operations (hashing, file conversion, OCR) run as tools, not as model reasoning.
6. **Portability of the relationship.** The memory layer uses open formats, so moving to another model or host keeps the relationship (Permanence).

## Open questions (to be answered by experiment, not by opinion)
- Where should the relationship memory live: on the device, in GrokBot's environment, or both with sync?
- How far does GrokBot's persistence go, and what must be rebuilt around it?
- What is the minimum model capability for each layer?
