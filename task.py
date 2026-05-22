"""Task model for the To-Do list manager."""

from datetime import datetime


class Task:
    """A single to-do item."""

    def __init__(self, task_id, title, done=False, created_at=None):
        self.id = task_id
        self.title = title
        self.done = done
        self.created_at = created_at or datetime.now().isoformat(timespec="seconds")

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "done": self.done,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            task_id=data["id"],
            title=data["title"],
            done=data.get("done", False),
            created_at=data.get("created_at"),
        )

    def __repr__(self):
        mark = "x" if self.done else " "
        return f"[{mark}] #{self.id} {self.title}"
