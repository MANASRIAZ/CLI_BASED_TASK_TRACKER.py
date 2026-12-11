import json
from models import Task


def load_tasks(filename="tasks.json"):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            raw_data = json.load(f)
        return [
            Task(
                item["task_id"],
                item["title"],
                item.get("tag", "general"),
                item.get("done", False),
            )
            for item in raw_data
        ]
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_tasks(tasks, filename="tasks.json"):
    data = [t.to_dict() for t in tasks]
    try:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        return True
    except OSError as e:
        print(f"\nError: '{filename}' save nahi ho saka ({e}).")
        return False