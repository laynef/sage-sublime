<p align="center">
  <img src="https://raw.githubusercontent.com/laynef/localkeep-sublime/main/lk-icon.png" width="96" alt="Local Keep AI" />
</p>

# Local Keep AI for Sublime Text

Local-first AI coding assistant for Sublime Text 4 — 1,000+ free models, no API key
required.

## Install

Not yet in Package Control. Install manually:

```bash
# macOS
git clone https://github.com/laynef/localkeep-sublime \
  "$HOME/Library/Application Support/Sublime Text/Packages/SageAI"

# Linux
git clone https://github.com/laynef/localkeep-sublime \
  "$HOME/.config/sublime-text/Packages/SageAI"

# Windows (PowerShell)
git clone https://github.com/laynef/localkeep-sublime `
  "$env:APPDATA\Sublime Text\Packages\SageAI"
```

The directory **must** be named `SageAI`. Restart Sublime Text afterwards.

## Requires

```bash
pip install local-keep-ai-cli
sage login
```

## Commands

Available from the Command Palette (`ctrl+shift+P` / `cmd+shift+P`) and from
**Tools → Local Keep AI**.

| Command | macOS | Windows/Linux |
|---|---|---|
| Local Keep AI: Explain Selection | `cmd+shift+e` | `ctrl+shift+e` |
| Local Keep AI: Refactor Selection | `cmd+shift+r` | `ctrl+shift+r` |
| Local Keep AI: Generate Tests for File | `cmd+shift+t` | `ctrl+shift+t` |
| Local Keep AI: Open Output Panel | `cmd+shift+s` | `ctrl+shift+s` |
| Local Keep AI: Generate Commit Message | — | — |
| Local Keep AI: Run Agentic Task... | — | — |
| Local Keep AI: List / Switch Models | — | — |

## Settings

**Preferences → Package Settings → Local Keep AI → Settings**

| Setting | Default | Description |
|---|---|---|
| `model` | `""` | Model to use; blank reads `~/.sage/config.json` |
| `context_lines` | `50` | Lines of surrounding context sent with code actions |
| `binary` | `""` | Explicit path to the `sage` binary; blank auto-discovers |

## Layout

```
main.py                     entry point Sublime auto-loads
local_keep_ai/plugin.py           plugin_loaded hook, settings
local_keep_ai/client.py           sage binary discovery + subprocess
local_keep_ai/commands.py         the seven *Command classes
Default.sublime-commands    Command Palette entries
Main.sublime-menu           Tools menu entries
```

Command names are derived from class names: `SageExplainCommand` → `lk_explain`.
Renaming a class without updating `Default.sublime-commands` and the keymaps
silently breaks the entry.

## License

MIT — [localkeep.ai](https://localkeep.ai)
