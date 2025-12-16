"""
In-memory + JSON persistent task store for the CLI Todo Application.
"""
from typing import List, Optional
from ..models.task import Task
import json
import os


class InMemoryTaskStore:
    """
    A simple in-memory store for tasks using a dictionary.
    Tasks are stored with their ID as the key and the Task object as the value.
    """
    def __init__(self):
        self._tasks = {}  # id -> Task
        self._next_id = 1

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        task = Task(
            id=self._next_id,
            title=title,
            description=description,
            is_completed=False
        )
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        return self._tasks.get(task_id)

    def list_tasks(self) -> List[Task]:
        return list(self._tasks.values())

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Optional[Task]:
        if task_id not in self._tasks:
            return None
        task = self._tasks[task_id]
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        return task

    def delete_task(self, task_id: int) -> bool:
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def complete_task(self, task_id: int) -> bool:
        if task_id in self._tasks:
            self._tasks[task_id].is_completed = True
            return True
        return False

    def incomplete_task(self, task_id: int) -> bool:
        if task_id in self._tasks:
            self._tasks[task_id].is_completed = False
            return True
        return False


# ---------------- JSON Persistent Store ----------------

class JSONTaskStore(InMemoryTaskStore):
    """
    JSON persistent task store.
    Inherits all methods from InMemoryTaskStore and saves tasks to a JSON file.
    """
    def __init__(self, file_path="tasks.json"):
        super().__init__()
        self.file_path = file_path
        self.load_tasks()

    def load_tasks(self):
        if os.path.exists(self.file_path):
            with open(self.file_path, "r") as f:
                try:
                    data = json.load(f)
                    self._tasks = {task['id']: Task(**task) for task in data}
                    if self._tasks:
                        self._next_id = max(self._tasks.keys()) + 1
                except json.JSONDecodeError:
                    self._tasks = {}
        else:
            self._tasks = {}

    def save_tasks(self):
        with open(self.file_path, "w") as f:
            json.dump([task.__dict__ for task in self._tasks.values()], f, indent=4)

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        task = super().add_task(title, description)
        self.save_tasks()
        return task

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Optional[Task]:
        task = super().update_task(task_id, title, description)
        self.save_tasks()
        return task

    def delete_task(self, task_id: int) -> bool:
        result = super().delete_task(task_id)
        self.save_tasks()
        return result

    def complete_task(self, task_id: int) -> bool:
        result = super().complete_task(task_id)
        self.save_tasks()
        return result

    def incomplete_task(self, task_id: int) -> bool:
        result = super().incomplete_task(task_id)
        self.save_tasks()
        return result
