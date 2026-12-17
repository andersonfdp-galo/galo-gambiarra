# galo-memory: a plugin for Grok Build and Claude Code

**The person's memory, in any agent.** Agents keep their memory inside the product. This plugin lets an agent read and update a memory that belongs to the **person**: a folder of plain Markdown files with history, which the person can carry to another agent, model or company.

- **What it does:** validates the memory folder, loads the current entries into the session as data, applies rules tested in public, and writes lasting changes back without erasing history (supersede, revoke).
- **What it does not do:** no network, no MCP server, no hooks, no credentials. The bundled script makes no network calls; it reads and writes the memory folder the person points to, and writes an export only to a file the person names. The pack it builds is read by the host assistant, so it reaches that assistant's model provider: that is why restricted entries never enter it.

## What it protects, and what it doesn't
| | State |
|---|---|
| Restricted entries left out of the pack | **Enforced in code** (tested) |
| Agent told to read through the pack, not open files | **Instruction in the skill.** Observed working after one fix ([evidence](EVIDENCE.md)) |
| Agent **unable** to open a restricted file | **Not provided.** Any tool with access to the folder can read it. For real isolation, keep restricted entries outside the agent's reach (another folder or device), or deny file access in the agent's own permission settings |
| File names and ids | **Not secret.** Validation errors name the file and id they concern, and the agent sees that output. Give restricted entries neutral names (`health-1.md`, not the diagnosis) |
| Two writers at once | **Not handled.** One writer is assumed. The skill checks a file name is free right before writing, which is best effort: nothing locks the folder, and another program writing at the same moment could still collide |
| Export: history vs. hand-off | `export` keeps the full history, revoked entries included. `export --current` hands over only what is true now. Neither erases anything |
- **Format:** [`galo-relationship-memory/v0.5`](../../prototype/relationship-memory/FORMAT.md). `scripts/galo_memory.py` is the same file as the [prototype](../../prototype/relationship-memory/), and a test keeps the two identical. Version 0.2.0 added validity windows (`valid_from`, `valid_until`); 0.3.0 adds `overrides` (which habit an exception pauses), the owner's time zone (`--tz`) and safe reading of older bundles; 0.3.1 tightens the skill's instructions after a second independent review (safe writes, exceptions with both dates, export only to a path the person names, no reading restricted entries). Version 0.3.1 was [submitted to the xAI plugin marketplace](https://github.com/xai-org/plugin-marketplace/pull/2599) on 2026-12-10, pinned to commit `c1c2e59`; as of 2026-12-17 the pull request is open, with no reply. The earlier package, pinned to commit `de1ffbe` (version 0.1.0, format v0.2), is kept as history.
- **Evidence for the rules:** [experiments](../../experiments/README.md), with criteria published before each run and the raw answers.

## Try it
Claude Code, for one session, without installing:
```bash
claude --plugin-dir /path/to/galo-gambiarra/plugins/galo-memory
```
Then: "My GALO memory is in ./memory. Which evening light do I prefer?"

Grok Build: the manifest is in `.grok-plugin/plugin.json`, following the [xAI plugin marketplace](https://github.com/xai-org/plugin-marketplace) layout. **Not yet run in Grok Build:** we don't have the Grok Build CLI.

## State
Version 0.3.1, experimental.
- **Tested:** structure, least privilege and the skill's commands, in CI (7 tests), plus the memory tool's 50. Independent security reviews by another vendor, findings fixed ([reviews](reviews/)): on 0.1.0, then on 0.3.0 before the marketplace submission. Checked locally with the xAI marketplace's own `validate-catalog.py` and `generate-plugin-index.py --check`, as a remote entry pinned to our commit: passed on 0.1.0 (`de1ffbe`) and on 0.3.0 (`f899f20`); rerun on the exact commit submitted, which the pull request names. **Passing those scripts is not approval by xAI**, and the plugin has not run in Grok Build.
- **Run:** three isolated Claude Code sessions ([evidence](EVIDENCE.md)). The first run found that the model read the files directly instead of using the skill, so the skill was fixed; restricted entries stayed out.
- **Not listed** in any marketplace. Submitting one is the owner's decision.

License: Apache-2.0. Independent project, not affiliated with xAI or Anthropic.
