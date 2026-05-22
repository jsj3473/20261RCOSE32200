"""JSON-backed persistence for tasks."""

import json
import os

from task import Task

DEFAULT_PATH = "tasks.json"


def load_tasks(path=DEFAULT_PATH):
    """Read tasks from disk; return an empty list if the file is missing."""
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as f:
        raw = json.load(f)
    return [Task.from_dict(item) for item in raw]


def save_tasks(tasks, path=DEFAULT_PATH):
    """Write tasks to disk as JSON."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump([t.to_dict() for t in tasks], f, indent=2, ensure_ascii=False)


def next_id(tasks):
    """Return the next free task id."""
    return max((t.id for t in tasks), default=0) + 1
