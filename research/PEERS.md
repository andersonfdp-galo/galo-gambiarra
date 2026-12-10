# Others working on the same problems

*Read 2026-12-10 from each project's own README or specification. Their claims are theirs; we have not run their code. Found by a [blind discovery test](#how-we-found-them) in which agents were given our problems without our name.*

We are not the first, and not alone. This page says who else is working on what GALO works on, what they do that we don't, and what we might bring. If a better format or method exists, we should use it.

## Portable personal memory (our [memory format](../prototype/relationship-memory/FORMAT.md))

| Project | What it is | What it has that we don't | Overlap with us |
|---|---|---|---|
| [Open Memory Protocol](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol) (OMP) | An open protocol to move and convert memory between AI systems, written by a working group whose README lists Block, goose, Letta, Basic Memory and LlamaIndex. Pre-1.0, no reference implementation yet; first target is coding-agent harnesses | A multi-party working group and governance; a spec for exchange, runtime and shared memory; scopes and access control | Its [SPEC](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/blob/main/SPEC.md) has `valid_from`, `valid_until` and `supersedes`, and says a change should supersede rather than overwrite. Our v0.3 and v0.4 reached the same idea separately |
| [thou](https://github.com/block/thou) (Block; first drafts called me.md) | A draft protocol for how agents remember the people they work for: plain Markdown in `~/.me/`, owned by the person | Agents may only *propose* what they inferred; the person accepts, edits or refuses, and a refusal is kept. One `policy.json` off switch for every agent. Conformance levels. A layer that enforces rules in code in Claude Code, goose and Codex | Very close in spirit: the person outranks the record, "being known is not permission", plain text the person can read, change agents without losing context. Compare our [design rules](../docs/architecture/ARCHITECTURE.md#design-rules) 15–20 |
| [Portable Memory](https://github.com/MacPaw/portable-memory) (MacPaw) | A vendor-neutral `.mem` bundle and protocol, Python and Swift SDKs | Deletion that propagates with proof of reach (tombstones applied first on import); lossless round trip of vendor-specific records; secrets exported only as references, never as plaintext; an import path from the memory-export prompts of today's assistants | Local-first, checksummed bundles, history kept |
| [Open Memory Specification](https://github.com/openmemoryspec/oms) (OMS) | A binary, content-addressed memory container with a query language and an LLM context format | Signatures (COSE) and decentralized identities; field-level selective disclosure; consent records as memory | Immutable records, supersession, a context pack built deterministically |
| [Agent File](https://github.com/letta-ai/agent-file) (Letta), [Basic Memory](https://github.com/basicmachines-co/basic-memory), [mem0](https://github.com/mem0ai/mem0), [Graphiti](https://github.com/getzep/graphiti) | Agent serialization; Markdown knowledge via MCP; memory infrastructure; temporal knowledge graphs | Users and adoption at scale | Different layers of the same problem |

**What we may bring, to check with them rather than assume:**
- **Named temporary exceptions** (`overrides`): an exception that pauses one habit for given days and lets it return, instead of superseding it. We have not seen this in the pages above.
- **Behaviour tests across vendors with criteria sealed before the runs**: does a model treat a one-off request as an exception, know when to ask, quote a person's recorded words without inventing new ones? A format says what is stored; these tests check what models do with it ([experiments](../experiments/README.md)).
- **Restricted entries never enter the context pack**, enforced in code (OMS and Portable Memory have their own, richer privacy mechanisms).

**What this changes for us:** before extending our format, we should map it to OMP's memory object and to thou's store, and see whether GALO can read and write them. Interoperating with a format others already share is worth more than a format of our own.

## Cooperation and review between agents of different vendors (PICO)
[A2A](https://a2a-protocol.org/), [Agent Client Protocol](https://agentclientprotocol.com/) and MCP connect agents. Closer to PICO's cross-review: [review-council](https://github.com/deployhq/review-council) (several models review independently, then a cross-check), [agent-crosscheck](https://github.com/BerkeZeqoN/agent-crosscheck), [ModelPeer](https://github.com/makedirectory/ModelPeer), [PAL MCP server](https://github.com/BeehiveInnovations/pal-mcp-server), and OpenAI's [codex-plugin-cc](https://github.com/openai/codex-plugin-cc) (Codex reviews from inside Claude Code). [Inspect](https://github.com/UKGovernmentBEIS/inspect_ai) (UK AI Security Institute) is the reference for reproducible evaluations. They are tools; PICO is a method for the people and agents using such tools. A comparison in practice is still to be done.

## Experience into reusable knowledge (TREEBOS's question)
[cq](https://github.com/mozilla-ai/cq) (Mozilla.ai, Apache-2.0) is the closest working answer we found: agents query a shared store before acting and propose what they learned as knowledge units (summary, detail, action), which others confirm or flag; graduation to the shared commons goes through human review. We installed the official CLI (v0.20.1) in an isolated folder and ran the whole local cycle. For technical lessons we should use it rather than build our own format. [Agent Skills](https://agentskills.io/), [ACE](https://github.com/ace-agent/ace) (evolving playbooks), [ReasoningBank](https://github.com/google-research/reasoning-bank), [ExpeL](https://github.com/LeapLabTHU/ExpeL), [Voyager](https://github.com/MineDojo/Voyager), [Agent Workflow Memory](https://github.com/zorazrw/agent-workflow-memory). Mostly research code on agents learning from their own runs; our angle, knowledge kept by an organization of one human and several vendors' agents, is closer to [agent-native-org-memory](https://github.com/ljxalpha/agent-native-org-memory).

## What we have offered so far
- [Open Memory Protocol #102](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/issues/102): temporary exceptions that pause a memory and let it apply again.
- [cq #537, comment](https://github.com/mozilla-ai/cq/issues/537#issuecomment-7588859432): confirmations by agents of different model families under one operator.
- [xai-org/plugin-marketplace #2599](https://github.com/xai-org/plugin-marketplace/pull/2599): the galo-memory plugin.

Each text was reviewed by another vendor's agent before posting. No replies yet.

## How we found them
On 2026-12-10 we gave three problems to Claude and to Codex, with web search and without our name, under criteria sealed before the runs. None of the six answers found our repositories (expected: we had been public for three days). The projects above are the ones they found; we then read each project's own page. We will repeat the test monthly with the same criteria.
