import json
from pathlib import Path

HISTORY_PATH = Path(__file__).resolve().parent.parent / "history.json"


def load_history():
    try:
        return json.loads(HISTORY_PATH.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def _write(names):
    HISTORY_PATH.write_text(json.dumps(names), encoding="utf-8")


def save_project(name):
    names = load_history()
    if name not in names:
        _write(names + [name])


def remove_project(name):
    _write([n for n in load_history() if n != name])