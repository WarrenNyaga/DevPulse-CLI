from utils.storage import load_data, save_data

class Project:
    def __init__(self, title, description, owner_id, project_id=None):
        self.title = title
        self.description = description
        self.owner_id = int(owner_id)

        if project_id is None:
            projects = load_data("projects.json")
            self.id = max([p["id"] for p in projects], default=0) + 1
        else:
            self.id = project_id

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "owner_id": self.owner_id,
        }

    @classmethod
    def create(cls, title, description, owner_id):
        users = load_data("users.json")
        if not any(u["id"] == int(owner_id) for u in users):
            raise ValueError(f"Owner User ID {owner_id} does not exist.")

        project = cls(title, description, owner_id)
        projects = load_data("projects.json")
        projects.append(project.to_dict())
        save_data("projects.json", projects)
        return project

    def __str__(self):
        return f"Project #{self.id}: {self.title} (owner: {self.owner_id})"