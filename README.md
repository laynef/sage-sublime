<p align="center">
  <img src="https://raw.githubusercontent.com/laynef/localkeep-sublime/main/lk-icon.png" width="96" alt="Local Keep AI" />
</p>

# Local Keep AI for Sublime Text

Local-first AI coding assistant for Sublime Text — 1,000+ models, no API key
required. Explain, refactor and test the code in front of you, write a commit
message from the staged diff, or hand off an agentic task, all against models
running on your own machine.

Requires **Sublime Text 4, build 4107 or newer** (the package runs on the Python
3.8 plugin host).

## Install

### Package Control

Submitted to the Package Control channel and awaiting review
([wbond/package_control_channel#9518](https://github.com/wbond/package_control_channel/pull/9518)).
Once merged: **Command Palette → Package Control: Install Package → Local Keep AI**.

### Manual

```bash
# macOS
git clone https://github.com/laynef/localkeep-sublime \
  "$HOME/Library/Application Support/Sublime Text/Packages/LocalKeepAI"

# Linux
git clone https://github.com/laynef/localkeep-sublime \
  "$HOME/.config/sublime-text/Packages/LocalKeepAI"
```

```powershell
# Windows
git clone https://github.com/laynef/localkeep-sublime `
  "$env:APPDATA\Sublime Text\Packages\LocalKeepAI"
```

The directory **must** be named `LocalKeepAI` — the Settings and Key Bindings
menu entries resolve `${packages}/LocalKeepAI/`, and Sublime imports the package
as the module `LocalKeepAI.main`. Restart Sublime Text afterwards.

## Requires the CLI

```bash
pip install local-keep-ai-cli
lk login
```

The package shells out to `lk` (falling back to the `localkeep` and `sage`
aliases) and never bundles it. Sublime Text launched from the Dock or Start menu
does not inherit your shell `PATH`, so `~/.local/bin`, pyenv shims, and the
Homebrew prefixes are probed as well. If yours lives somewhere else, set
`binary` in the settings.

## Commands

All seven live in the Command Palette (`cmd+shift+P` / `ctrl+shift+P`) under
**Local Keep AI:**, and in **Tools → Local Keep AI**.

| Command | What it does |
|---|---|
| Explain Selection | Explains the selected code, or the whole buffer if nothing is selected |
| Refactor Selection | Rewrites the selection and streams the result to the panel |
| Generate Tests for File | Writes tests for the current file |
| Generate Commit Message | Reads the staged diff of the enclosing repo |
| Run Agentic Task... | Prompts for a task and runs it against the project |
| List / Switch Models | Picks the model for subsequent commands |
| Open Output Panel | Reopens the streaming output panel |

## Key bindings

**None are shipped.** Every chord this package might claim is one another
package may already own, so the platform keymaps are empty.

Suggestions live in `Example.sublime-keymap`, which Sublime Text never loads.
Open **Preferences → Package Settings → LocalKeepAI → Key Bindings** (also in
the Command Palette) — it opens the defaults beside your own keymap — and copy
across whichever you want:

```jsonc
[
  { "keys": ["super+shift+e"], "command": "lk_explain" },
  { "keys": ["super+shift+r"], "command": "lk_refactor" },
  { "keys": ["super+shift+t"], "command": "lk_generate_tests" },
  { "keys": ["super+shift+l"], "command": "lk_open_panel" }
]
```

Use `ctrl` in place of `super` on Windows and Linux.

## Settings

**Preferences → Package Settings → LocalKeepAI → Settings**

| Setting | Default | Description |
|---|---|---|
| `model` | `""` | Model to use; blank reads the CLI config at `~/.sage/config.json` |
| `context_lines` | `50` | Lines of surrounding context sent with code actions |
| `binary` | `""` | Explicit path to the `lk` binary; blank auto-discovers |

## Layout

```
main.py                       entry point Sublime auto-loads
local_keep_ai/plugin.py       plugin_loaded hook, settings access
local_keep_ai/client.py       lk binary discovery + streaming subprocess
local_keep_ai/commands.py     the seven *Command classes
Default.sublime-commands      Command Palette entries
Main.sublime-menu             Tools menu + Preferences → Package Settings
LocalKeepAI.sublime-settings  the three settings, with defaults
Default ($platform).sublime-keymap   empty — no bindings are shipped
Example.sublime-keymap        binding suggestions, never loaded by Sublime
.python-version               3.8 — selects the modern plugin host
.gitattributes                export-ignore, so installs stay runtime-only
```

Command names are derived from class names: `LkExplainCommand` → `lk_explain`.
Renaming a class without updating `Default.sublime-commands` and
`Main.sublime-menu` silently breaks the entry — the palette row disappears
rather than erroring.

`main.py` must import the commands with **relative** imports. Sublime puts
`Packages/` on `sys.path` and loads the entry point as `LocalKeepAI.main`; the
package folder itself is never on `sys.path`, so a bare
`from local_keep_ai.commands import ...` raises `ModuleNotFoundError` and all
seven commands vanish at once.

## License

MIT — [localkeep.ai](https://localkeep.ai)
