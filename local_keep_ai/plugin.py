"""Local Keep AI — Sublime Text package entry point."""
import sublime
import sublime_plugin

_settings = None


def plugin_loaded():
    global _settings
    _settings = sublime.load_settings("Local Keep AI.sublime-settings")


def get_settings():
    return _settings or sublime.load_settings("Local Keep AI.sublime-settings")
