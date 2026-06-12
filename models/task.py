from utils.storage import load_data, save_data

class Task:
    def __init__(self, title, project_id, assigned_to_id, status="Pending", task_id=None):
        self.title = title
        self.project_id = int(project_id)
        self.assigned_to_id = int(assigned_to_id)
        self._status = status
        
        if task_id is None:
            tasks = load_data("tasks.json")
            self.id = max([t["id"] for t in tasks], default=0) + 1
        else:
            self.id = task_id

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, new_status):
        valid_statuses = ["Pending", "In Progress", "Complete"]
        if new_status in valid_statuses:
            self._status = new_status
        else:
            raise ValueError(f"Invalid status. Choose from: {valid_statuses}")

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "project_id": self.project_id,
            "assigned_to_id": self.assigned_to_id,
            "status": self._status
        }

    @classmethod
    def create(cls, title, project_id, assigned_to_id):
        projects = load_data("projects.json")
        users = load_data("users.json")
        if not any(p["id"] == int(project_id) for p in projects):
            raise ValueError(f"Project ID {project_id} does not exist.")
        if not any(u["id"] == int(assigned_to_id) for u in users):
            raise ValueError(f"User ID {assigned_to_id} does not exist.")

        task = cls(title, project_id, assigned_to_id)
        tasks = load_data("tasks.json")
        tasks.append(task.to_dict())
        save_data("tasks.json", tasks)
        return task

    def __str__(self):
        return f"Task #{self.id}: {self.title} [{self._status}]"