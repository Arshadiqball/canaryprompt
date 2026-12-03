"""A prompt file is kept only when every canary still matches."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['policybench']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import policybench

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, actual):
    def runner(prompt, canary):
        return actual
    results = policybench.run_canaries("be precise", [{"id": "month", "expect": "March"}], runner)
    path = Path(directory) / "prompt.txt"
    try:
        policybench.save_prompt(path, "be precise", results)
    except RuntimeError as exc:
        return _refuse(str(exc))
    return _keep(directory, path.read_text(encoding="utf-8"))
