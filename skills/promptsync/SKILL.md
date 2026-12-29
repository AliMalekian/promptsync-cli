---
name: promptsync
description: Sync one single source-of-truth rules file (PROMPT_RULES.md) across CLAUDE.md, AGENTS.md, .cursorrules, Copilot, and Antigravity with backups and diffs.
---

# PromptSync

Use this skill when a project needs consistent agent instructions across Claude Code (`CLAUDE.md`), Codex (`AGENTS.md`), Cursor (`.cursorrules`), GitHub Copilot (`.github/copilot-instructions.md`), and Antigravity (`.antigravity/rules.md`).

## Commands

- Create starter `PROMPT_RULES.md`:
  ``bash
  python e:/promptsync-cli/promptsync.py --root "<project>" init
  ``
- Check sync status:
  ``bash
  python e:/promptsync-cli/promptsync.py --root "<project>" status
  ``
- Preview diff:
  ``bash
  python e:/promptsync-cli/promptsync.py --root "<project>" diff
  ``
- Sync all targets (creates automatic backups):
  ``bash
  python e:/promptsync-cli/promptsync.py --root "<project>" sync
  ``
