from dataclasses import dataclass


@dataclass(slots=True)
class Task:
    title: str
    description: str = ""
    completed: bool = False

