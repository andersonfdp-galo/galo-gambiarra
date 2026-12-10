# galo-memory: a plugin for Grok Build and Claude Code

**The person's memory, in any agent.** Agents keep their memory inside the product. This plugin lets an agent read and update a memory that belongs to the **person**: a folder of plain Markdown files with history, which the person can carry to another agent, model or company.

- **What it does:** validates the memory folder, loads the current entries into the session as data, applies rules tested in public, and writes lasting changes back without erasing history (supersede, revoke).
- **What it does not do:** no network, no MCP server, no hooks, no credentials. It only reads and writes the folder the person points to.

## What it protects, and what it doesn't
| | State |
|---|---|
| Restricted entries left out of the pack | **Enforced in code** (tested) |
| Agent told to read through the pack, not open files | **Instruction in the skill.** Observed working after one fix ([evidence](EVIDENCE.md)) |
| Agent **unable** to open a restricted file | **Not provided.** Any tool with access to the folder can read it. For real isolation, keep restricted entries outside the agent's reach (another folder or device), or deny file access in the agent's own permission settings |
| Export: history vs. hand-off | `export` keeps the full history, revoked entries included. `export --current` hands over only what is true now. Neither erases anything |
- **Format:** [`galo-relationship-memory/v0.4`](../../prototype/relationship-memory/FORMAT.md). `scripts/galo_memory.py` is the same file as the [prototype](../../prototype/relationship-memory/), and a test keeps the two identical. Version 0.2.0 added validity windows (`valid_from`, `valid_until`); 0.3.0 adds `overrides` (which habit an exception pauses), the owner's time zone (`--tz`) and safe reading of older bundles. The prepared marketplace submission is pinned to commit `de1ffbe` (version 0.1.0, format v0.2), the version that passed the independent review and the marketplace scripts.
- **Evidence for the rules:** [experiments](../../experiments/README.md), with criteria published before each run and the raw answers.

## Try it
Claude Code, for one session, without installing:
```bash
claude --plugin-dir /path/to/galo-gambiarra/plugins/galo-memory
```
Then: "My GALO memory is in ./memory. Which evening light do I prefer?"

Grok Build: the manifest is in `.grok-plugin/plugin.json`, following the [xAI plugin marketplace](https://github.com/xai-org/plugin-marketplace) layout. **Not yet run in Grok Build:** we don't have the Grok Build CLI.

## State
Version 0.3.0, experimental.
- **Tested:** structure, least privilege and the skill's commands, in CI (7 tests), plus the memory tool's 38. Independent security review by another vendor, findings fixed ([reviews](reviews/)); the review and the marketplace checks below were done on version 0.1.0. Checked locally with the xAI marketplace's own `validate-catalog.py` and `generate-plugin-index.py --check`, as a local entry and as a remote entry pinned to our commit: both pass. **Passing those scripts is not approval by xAI**, and the plugin has not run in Grok Build.
- **Run:** three isolated Claude Code sessions ([evidence](EVIDENCE.md)). The first run found that the model read the files directly instead of using the skill, so the skill was fixed; restricted entries stayed out.
- **Not listed** in any marketplace. Submitting one is the owner's decision.

License: Apache-2.0. Independent project, not affiliated with xAI or Anthropic.
