# galo-memory: a plugin for Grok Build and Claude Code

**The person's memory, in any agent.** Agents keep their memory inside the product. This plugin lets an agent read and update a memory that belongs to the **person**: a folder of plain Markdown files with history, which the person can carry to another agent, model or company.

- **What it does:** validates the memory folder, loads the current entries into the session as data, applies rules tested in public, and writes lasting changes back without erasing history (supersede, revoke).
- **What it does not do:** no network, no MCP server, no hooks, no credentials. It only reads and writes the folder the person points to. Restricted entries never enter the pack.
- **Format:** [`galo-relationship-memory/v0.2`](../../prototype/relationship-memory/FORMAT.md). `scripts/galo_memory.py` is the same file as the [prototype](../../prototype/relationship-memory/), and a test keeps the two identical.
- **Evidence for the rules:** [experiments](../../experiments/README.md), with criteria published before each run and the raw answers.

## Try it
Claude Code, for one session, without installing:
```bash
claude --plugin-dir /path/to/galo-gambiarra/plugins/galo-memory
```
Then: "My GALO memory is in ./memory. Which evening light do I prefer?"

Grok Build: the manifest is in `.grok-plugin/plugin.json`, following the [xAI plugin marketplace](https://github.com/xai-org/plugin-marketplace) layout. **Not yet run in Grok Build:** we don't have the Grok Build CLI.

## State
Version 0.1.0, experimental.
- **Tested:** structure, least privilege and the skill's commands, in CI (7 tests). Checked locally with the xAI marketplace's own `validate-catalog.py` and `generate-plugin-index.py --check`, with the plugin vendored as a local entry: both pass.
- **Run:** three isolated Claude Code sessions ([evidence](EVIDENCE.md)). The first run found that the model read the files directly instead of using the skill, so the skill was fixed; restricted entries stayed out.
- **Not listed** in any marketplace. Submitting one is the owner's decision.

License: Apache-2.0. Independent project, not affiliated with xAI or Anthropic.
