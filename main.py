"""
Sage AI — Sublime Text package entry point.
This file is auto-loaded by Sublime Text when the SageAI package is installed.
It imports all commands from sage_ai/ so Sublime Text discovers them.
"""

def plugin_loaded():
    from sage_ai.plugin import plugin_loaded as _pl
    _pl()


# Import all command classes at module level so Sublime Text discovers them
# (Sublime scans for sublime_plugin.*Command subclasses in loaded modules)
from sage_ai.commands import (
    SageExplainCommand,
    SageRefactorCommand,
    SageGenerateTestsCommand,
    SageCommitMessageCommand,
    SageRunTaskCommand,
    SageListModelsCommand,
    SageOpenPanelCommand,
)
