"""Local Keep AI CLI subprocess client for Sublime Text."""
import json
import os
import shutil
import subprocess
import sys
import threading
from pathlib import Path

# `lk` is the command the CLI installs; `localkeep` and `sage` are the aliases
# it also ships, so older installs keep working. Sublime Text is usually
# launched from the Dock rather than a shell, so PATH alone is not enough —
# probe the common install directories too.
CANDIDATES = [
    candidate
    for name in ("lk", "localkeep", "sage")
    for candidate in (
        name,
        str(Path.home() / ".local" / "bin" / name),
        str(Path.home() / ".pyenv" / "shims" / name),
        "/opt/homebrew/bin/" + name,
        "/usr/local/bin/" + name,
    )
]


def find_binary():
    for p in CANDIDATES:
        if shutil.which(p):
            return p
    raise RuntimeError(
        "Local Keep AI CLI not found.\n"
        "Install: pip install local-keep-ai-cli && lk login\n"
        'Or set "binary" in Preferences → Package Settings → LocalKeepAI → Settings.'
    )


def no_window_kwargs():
    """subprocess kwargs that stop Windows flashing a console window.

    Sublime Text runs under pythonw.exe, which has no console attached, so every
    console binary we launch (lk, git) would otherwise pop up its own window for
    as long as it runs. STARTF_USESHOWWINDOW/SW_HIDE hides the window that would
    be created; CREATE_NO_WINDOW stops one being created at all. Returns an empty
    dict off Windows, where none of these constants exist.
    """
    if sys.platform != "win32":
        return {}
    startupinfo = subprocess.STARTUPINFO()
    startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
    startupinfo.wShowWindow = subprocess.SW_HIDE
    return {
        "startupinfo": startupinfo,
        "creationflags": subprocess.CREATE_NO_WINDOW,
    }


def read_default_model():
    cfg_path = Path.home() / ".sage" / "config.json"
    try:
        data = json.loads(cfg_path.read_text())
        return data.get("default_model") or "openrouter:google/gemma-4-31b-it:free"
    except Exception:
        return "cloud:qwen3-coder"


def run_async(args, cwd, on_chunk, on_done=None):
    """Run sage in a background thread, calling on_chunk(line) per output line."""
    def _worker():
        try:
            binary = find_binary()
            # LK_TRUST asks the CLI for the confidence line. An ENV VAR, not
            # the --trust flag: an older `lk` answers an unknown option with
            # exit 2 and "No such option", breaking every chat rather than
            # omitting a line.
            env = {**os.environ, "NO_COLOR": "1", "TERM": "dumb", "LK_TRUST": "1"}
            proc = subprocess.Popen(
                [binary] + args, cwd=cwd,
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                env=env, text=True, bufsize=1,
                **no_window_kwargs()
            )
            for line in proc.stdout:
                on_chunk(line.rstrip("\n"))
            proc.wait()
            if on_done:
                on_done(proc.returncode)
        except FileNotFoundError:
            on_chunk("Error: lk binary not found. Install: pip install local-keep-ai-cli && lk login")
            if on_done:
                on_done(-1)
        except Exception as e:
            on_chunk(f"Error: {e}")
            if on_done:
                on_done(-1)

    t = threading.Thread(target=_worker, daemon=True)
    t.start()
    return t
