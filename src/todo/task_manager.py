from typing import Dict
from .models import Task


class TaskManager:
    def __init__(self) -> None:
        self._tasks: Dict[str, Task] = {}

    def add_task(self, title: str, description: str = "") -> None:
        self._tasks[title] = Task(title=title, description=description)

    def get_task(self, title: str) -> Task:
        return self._tasks[title]

