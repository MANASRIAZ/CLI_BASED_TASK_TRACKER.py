class Task:
    def __init__(self, task_id, title, tag="general", done=False):
        self.task_id = task_id
        self.title = title
        self.tag = tag
        self.done = done

    def mark_done(self):
        self.done = True

    def to_dict(self):
        return {
            "task_id": self.task_id,
            "title": self.title,
            "tag": self.tag,
            "done": self.done,
        }