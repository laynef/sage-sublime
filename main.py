"""
Local Keep AI — Sublime Text package entry point.
This file is auto-loaded by Sublime Text when the package is installed.
It imports all commands from local_keep_ai/ so Sublime Text discovers them.
"""

def plugin_loaded():
    from .local_keep_ai.plugin import plugin_loaded as _pl
    _pl()


# Import all command classes at module level so Sublime Text discovers them
# (Sublime scans for sublime_plugin.*Command subclasses in loaded modules).
#
# These MUST be relative imports. Sublime puts `Packages/` on sys.path and loads
# this file as the module `LocalKeepAI.main` — the package folder itself is never on
# sys.path, so a bare `from local_keep_ai.commands import ...` raises
# ModuleNotFoundError and the whole package silently fails to load, taking all
# seven commands with it. `local_keep_ai/commands.py` already uses `from . import client`
# for the same reason.
from .local_keep_ai.commands import (
    LkExplainCommand,
    LkRefactorCommand,
    LkGenerateTestsCommand,
    LkCommitMessageCommand,
    LkRunTaskCommand,
    LkListModelsCommand,
    LkOpenPanelCommand,
)
