<div align="center">
  <img src="assets/logo.png" alt="PromptSync Logo" width="128" height="128" />
  <h1>PromptSync</h1>
  <p><strong>Write AI Agent Rules Once (PROMPT_RULES.md) &amp; Sync Across CLAUDE.md, AGENTS.md, .cursorrules, Copilot &amp; Antigravity</strong></p>

  <p>
    <img src="https://img.shields.io/badge/Python-3.8%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.8+" />
    <img src="https://img.shields.io/badge/Antigravity%20%7C%20Claude%20%7C%20Codex-Plugin%20Ready-14B8A6?style=flat-square" alt="Agent Ready" />
    <img src="https://img.shields.io/badge/Zero%20Dependencies-Stdlib%20Only-22C55E?style=flat-square" alt="Zero Dependencies" />
    <img src="https://github.com/AliMalekian/promptsync-cli/actions/workflows/ci.yml/badge.svg" alt="CI Status" />
    <img src="https://img.shields.io/badge/License-MIT-F59E0B?style=flat-square" alt="MIT License" />
  </p>
</div>

---

## Why PromptSync?

Every AI coding tool reads a different instructions file. Maintaining separate copies causes drift.

**PromptSync** keeps one single source of truth (`PROMPT_RULES.md`) and syncs it automatically to:
- `CLAUDE.md` (Claude Code)
- `AGENTS.md` (Codex & multi-agent standard)
- `.cursorrules` (Cursor)
- `.github/copilot-instructions.md` (GitHub Copilot)
- `.antigravity/rules.md` (Antigravity)

## Usage by Platform

### Standalone CLI & Interactive Menu
``bash
python promptsync.py
python promptsync.py init
python promptsync.py status      # exit 1 if any file is out of sync (great for CI)
python promptsync.py diff
python promptsync.py sync        # creates timestamped backups automatically
python promptsync.py sync --dry-run
``

### Antigravity / Claude Code / Codex Packaging
- **Antigravity:** `plugin.json` + `skills/promptsync/SKILL.md`
- **Claude Code:** `.claude-plugin/plugin.json` + `skills/promptsync/SKILL.md`
- **Codex:** `AGENTS.md` + `skills/promptsync/SKILL.md`

## Testing
``bash
python -m unittest discover -v
``

## License
Released under the [MIT License](LICENSE).

---

## Complete Zero-Dependency Toolkit

### AI Agent & Developer Tools
| Tool | Purpose |
| :--- | :--- |
| **[Smart RTL](https://github.com/AliMalekian/smart-rtl)** | BiDi RTL/LTR Markdown converter & VS Code extension keeping code blocks strictly LTR |
| **[AgentGuard](https://github.com/AliMalekian/agentguard-cli)** | Command safety shield & `PreToolUse` JSON hook for AI coding agents |
| **[TokenTrim](https://github.com/AliMalekian/tokentrim-cli)** | Log compressor, context packer & token-savings estimator |
| **[PromptSync](https://github.com/AliMalekian/promptsync-cli)** | Sync one `PROMPT_RULES.md` across CLAUDE.md, AGENTS.md, .cursorrules, Copilot & Antigravity |
| **[MCP-Doctor](https://github.com/AliMalekian/mcp-doctor)** | MCP JSON config health checker across Claude, Cursor, VS Code & Antigravity |

### Windows & Linux System Tools
| Tool | Purpose |
| :--- | :--- |
| **[NetFix](https://github.com/AliMalekian/netfix-tool)** | Network repair, proxy/DNS reset, captive portal helper & live speed monitor |
| **[PortGuard](https://github.com/AliMalekian/portguard-tool)** | Port inspector, conflict detector, dev-port dashboard & process manager |
| **[DiskRescue](https://github.com/AliMalekian/diskrescue-tool)** | Storage analyzer, large-file finder & safe temp/dev cache cleaner |
| **[PCInspect](https://github.com/AliMalekian/pcinspect-tool)** | Used PC hardware health checker, battery report & CPU/RAM/Disk benchmark |
| **[SpeedTune](https://github.com/AliMalekian/speedtune-tool)** | Low-resource performance tuner, Hibernate/Sleep & startup app manager |
