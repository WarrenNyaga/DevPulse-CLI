from utils.storage import load_data, save_data

class User:
    def __init__(self, name, email, user_id=None):
        self.name = name
        self.email = email
        if user_id is None:
            users = load_data("users.json")
            self.id = max([u["id"] for u in users], default=0) + 1
        else:
            self.id = user_id

    def to_dict(self):
        return {"id": self.id, "name": self.name, "email": self.email}

    @classmethod
    def create(cls, name, email):
        user = cls(name, email)
        users = load_data("users.json")
        users.append(user.to_dict())
        save_data("users.json", users)
        return user

    def __str__(self):
        return f"User #{self.id}: {self.name} ({self.email})"