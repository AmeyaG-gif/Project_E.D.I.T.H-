import json
import os

class MemoryManager:
    def __init__(self, filepath="memory.json"):
        self.filepath = filepath
        self.data = self._load_memory()

    def _load_memory(self):
        if os.path.exists(self.filepath):
            try:
                with open(self.filepath, 'r') as f:
                    return json.load(f)
            except:
                return {}
        return {
            "projects": [],
            "preferences": {},
            "academic_goals": ["Master Python Data Science", "Complete NIOS 12th Exams"],
            "business": "Aniverse Garage",
            "context": []
        }

    def save_memory(self):
        with open(self.filepath, 'w') as f:
            json.dump(self.data, f, indent=4)

    def add_context(self, user_statement):
        self.data["context"].append(user_statement)
        if len(self.data["context"]) > 10:
            self.data["context"].pop(0)
        self.save_memory()

    def update_project(self, project_name):
        if project_name not in self.data["projects"]:
            self.data["projects"].append(project_name)
            self.save_memory()

    def get_context(self):
        return self.data.get("context", [])
