from typing import Dict, List
from .models import Task
from .exceptions import EmptyTitleError, DuplicateTitleError, TaskNotFoundError


class TaskManager:
    def __init__(self) -> None:
        self._tasks: Dict[str, Task] = {}

    def _clean_title(self, title: str) -> str:
        if not isinstance(title, str):
            raise TypeError("title must be a string")
        return title.strip()

    def add_task(self, title: str, description: str = "") -> None:
        title_clean = self._clean_title(title)
        if not title_clean:
            raise EmptyTitleError("title cannot be empty or whitespace")
        if title_clean in self._tasks:
            raise DuplicateTitleError(f"task with title '{title_clean}' already exists")
        if not isinstance(description, str):
            raise TypeError("description must be a string")
        self._tasks[title_clean] = Task(title=title_clean, description=description)

    def get_task(self, title: str) -> Task:
        key = self._clean_title(title)
        try:
            return self._tasks[key]
        except KeyError:
            raise TaskNotFoundError(f"task '{key}' not found")

    def list_tasks(self) -> List[Task]:
        return list(self._tasks.values())

    def complete_task(self, title: str) -> None:
        task = self.get_task(title)
        task.completed = True

    def remove_task(self, title: str) -> None:
        key = self._clean_title(title)
        if key not in self._tasks:
            raise TaskNotFoundError(f"task '{key}' not found")
        del self._tasks[key]
