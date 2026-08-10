"""Local Keep AI CLI subprocess client for Sublime Text."""
import json
import os
import shutil
import subprocess
import threading
from pathlib import Path

CANDIDATES = [
    "sage",
    str(Path.home() / ".local" / "bin" / "sage"),
    str(Path.home() / ".pyenv" / "shims" / "sage"),
    "/opt/homebrew/bin/sage",
    "/usr/local/bin/sage",
]


def find_binary():
    for p in CANDIDATES:
        if shutil.which(p):
            return p
    raise RuntimeError(
        "sage not found.\nInstall: pip install local-keep-ai-cli && sage login"
    )


def read_default_model():
    cfg_path = Path.home() / ".sage" / "config.json"
    try:
        data = json.loads(cfg_path.read_text())
        return data.get("default_model") or "cloud:qwen3-coder"
    except Exception:
        return "cloud:qwen3-coder"


def run_async(args, cwd, on_chunk, on_done=None):
    """Run sage in a background thread, calling on_chunk(line) per output line."""
    def _worker():
        try:
            binary = find_binary()
            env = {**os.environ, "NO_COLOR": "1", "TERM": "dumb"}
            proc = subprocess.Popen(
                [binary] + args, cwd=cwd,
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                env=env, text=True, bufsize=1
            )
            for line in proc.stdout:
                on_chunk(line.rstrip("\n"))
            proc.wait()
            if on_done:
                on_done(proc.returncode)
        except FileNotFoundError:
            on_chunk("Error: sage binary not found. Install: pip install local-keep-ai-cli")
            if on_done:
                on_done(-1)
        except Exception as e:
            on_chunk(f"Error: {e}")
            if on_done:
                on_done(-1)

    t = threading.Thread(target=_worker, daemon=True)
    t.start()
    return t
