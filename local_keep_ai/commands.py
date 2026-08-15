"""All Local Keep AI Sublime Text commands."""
import sublime
import sublime_plugin

from . import client


def _get_panel(window):
    panel = window.find_output_panel("sage")
    if panel is None:
        panel = window.create_output_panel("sage")
        panel.settings().set("word_wrap", True)
        panel.settings().set("font_face", "Monospace")
    return panel


def _show_panel(window):
    window.run_command("show_panel", {"panel": "output.sage"})
    return _get_panel(window)


def _panel_write(view, text):
    view.run_command("append", {"characters": text + "\n", "scroll_to_end": True})


def _get_context(view):
    sel = view.sel()
    selected = view.substr(sel[0]) if sel and not sel[0].empty() else ""
    file_path = view.file_name() or ""
    language = view.settings().get("syntax", "").split("/")[-1].replace(".sublime-syntax", "").lower()
    folders = view.window().folders() if view.window() else []
    cwd = folders[0] if folders else "."
    return selected, file_path, language, cwd


class LkExplainCommand(sublime_plugin.TextCommand):
    def run(self, edit):
        selected, file_path, lang, cwd = _get_context(self.view)
        model = client.read_default_model()
        panel = _show_panel(self.view.window())
        _panel_write(panel, f"⟡ Local Keep AI: Explain [{model}]")

        if file_path and not selected:
            args = ["ask", "--model", model, "--file", file_path, "Explain this file."]
        else:
            prompt = f"Language: {lang}\nFile: {file_path}\n\n```\n{selected}\n```\n\nExplain this code."
            args = ["ask", "--model", model, "--raw", prompt]

        client.run_async(args, cwd, on_chunk=lambda l: _panel_write(panel, l))

    def is_enabled(self):
        return self.view.file_name() is not None or not self.view.sel()[0].empty()


class LkRefactorCommand(sublime_plugin.TextCommand):
    def run(self, edit):
        selected, file_path, lang, cwd = _get_context(self.view)
        if not selected:
            sublime.status_message("Local Keep AI: select code to refactor first")
            return
        model = client.read_default_model()
        panel = _show_panel(self.view.window())
        _panel_write(panel, f"⟡ Local Keep AI: Refactor [{model}]")
        prompt = f"Language: {lang}\nFile: {file_path}\n\n```\n{selected}\n```\n\nRefactor for clarity and best practices."
        client.run_async(["run", "--model", model, "--quiet", "--prompt", prompt],
                         cwd, on_chunk=lambda l: _panel_write(panel, l))


class LkGenerateTestsCommand(sublime_plugin.TextCommand):
    def run(self, edit):
        _, file_path, lang, cwd = _get_context(self.view)
        if not file_path:
            sublime.status_message("Local Keep AI: save the file first")
            return
        model = client.read_default_model()
        panel = _show_panel(self.view.window())
        _panel_write(panel, f"⟡ Local Keep AI: Generate Tests [{model}]")
        client.run_async(
            ["ask", "--model", model, "--file", file_path,
             "Generate comprehensive unit tests covering happy paths, edge cases, and errors."],
            cwd, on_chunk=lambda l: _panel_write(panel, l)
        )


class LkCommitMessageCommand(sublime_plugin.WindowCommand):
    def run(self):
        folders = self.window.folders()
        cwd = folders[0] if folders else "."
        import subprocess
        try:
            diff = subprocess.run(
                ["git", "diff", "--staged"], cwd=cwd,
                capture_output=True, text=True, timeout=5,
                **client.no_window_kwargs()
            ).stdout
        except Exception:
            diff = ""
        if not diff.strip():
            sublime.message_dialog("Local Keep AI: No staged changes. Run git add first.")
            return
        model = client.read_default_model()
        panel = _show_panel(self.window)
        _panel_write(panel, f"⟡ Local Keep AI: Commit Message [{model}]")
        prompt = f"Write a git commit message (conventional commits) for:\n\n{diff}"
        client.run_async(["ask", "--model", model, "--raw", prompt],
                         cwd, on_chunk=lambda l: _panel_write(panel, l))


class LkRunTaskCommand(sublime_plugin.WindowCommand):
    def run(self):
        self.window.show_input_panel("Local Keep AI task:", "", self._on_done, None, None)

    def _on_done(self, task):
        if not task.strip():
            return
        folders = self.window.folders()
        cwd = folders[0] if folders else "."
        model = client.read_default_model()
        panel = _show_panel(self.window)
        _panel_write(panel, f"⟡ Local Keep AI: Run [{model}] — {task[:60]}")
        client.run_async(["run", "--model", model, "--quiet", "--prompt", task],
                         cwd, on_chunk=lambda l: _panel_write(panel, l))


class LkListModelsCommand(sublime_plugin.WindowCommand):
    def run(self):
        import subprocess
        try:
            binary = client.find_binary()
            out = subprocess.run([binary, "models", "--all"], capture_output=True,
                                 text=True, timeout=15,
                                 **client.no_window_kwargs()).stdout
        except Exception as e:
            sublime.message_dialog(f"Local Keep AI: {e}")
            return
        panel = _show_panel(self.window)
        _panel_write(panel, "=== Available Local Keep AI Models ===")
        _panel_write(panel, out)
        _panel_write(panel, "=== Use: lk config set default_model <model> ===")


class LkOpenPanelCommand(sublime_plugin.WindowCommand):
    def run(self):
        _show_panel(self.window)
