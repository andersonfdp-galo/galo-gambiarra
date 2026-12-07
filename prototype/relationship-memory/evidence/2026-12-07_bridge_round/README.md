# Bridge round, 2026-12-07 (experiment)

One person's request plus a context pack from the fictional sample memory went into a durable local inbox; a new Claude session (`claude-haiku-5-5`) answered; a new session of an OpenAI model via Codex CLI reviewed the answer against the pack; the review came back to the person's inbox.

| Measure | Result |
|---|---|
| Human interventions | 1 (the request) |
| Messages carried by hand between steps | 0 |
| Restricted entries withheld from external models | 1 of 7 |
| Reviewer verdict | `ISSUES`: the plan left out the 9 pm news, added an unrequested note, and suggested deleting a deliberate test entry |

`transport_export.json` holds every envelope (request, result, review) with its SHA-256; `bridge_report.json` the measures. The transport component is Codex's and will be added to this repository by its author; until then this round is reproducible from the project's working files, not from this repository alone.

**Limits:** one round, synthetic data, new sessions (not the agents' historic conversations), no Grok.
