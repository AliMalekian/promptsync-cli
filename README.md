<div align="center">
  <img src="assets/logo.png" alt="PromptSync Logo" width="128" height="128" />
  <h1>PromptSync</h1>
  <p><strong>Write Agent Rules Once, Sync Everywhere: CLAUDE.md, AGENTS.md, .cursorrules, Copilot &amp; Antigravity</strong></p>

  <p>
    <img src="https://img.shields.io/badge/Python-3.8%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.8+" />
    <img src="https://img.shields.io/badge/Zero%20Dependencies-Stdlib%20Only-22C55E?style=flat-square" alt="Zero Dependencies" />
    <img src="https://github.com/AliMalekian/promptsync-cli/actions/workflows/ci.yml/badge.svg" alt="CI Status" />
    <img src="https://img.shields.io/badge/License-MIT-F59E0B?style=flat-square" alt="MIT License" />
  </p>
</div>

---

## Why PromptSync?

Teams using multiple AI coding tools end up maintaining duplicate copies of the same rules across `CLAUDE.md`, `AGENTS.md`, `.cursorrules`, `.github/copilot-instructions.md`, and `.antigravity/rules.md`.

**PromptSync** keeps one single source of truth (`PROMPT_RULES.md`) and syncs it everywhere with automatic backups and diff previews.

---

## Quick Start

```bash
# Interactive menu
python promptsync.py

# Create starter PROMPT_RULES.md
python promptsync.py init

# Sync all agent rule files (with automatic backup)
python promptsync.py sync

# Check drift in CI (exit 1 if outdated)
python promptsync.py status

# Preview exact changes
python promptsync.py diff
```

---

## License

Released under the [MIT License](LICENSE).
