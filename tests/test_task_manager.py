import pytest
from todo.task_manager import TaskManager
from todo.exceptions import EmptyTitleError


def test_add_task_success():
    tm = TaskManager()
    tm.add_task("Pagar contas", "Pagar água e luz")
    task = tm.get_task("Pagar contas")
    assert task.title == "Pagar contas"
    assert task.description == "Pagar água e luz"
    assert task.completed is False


def test_add_task_reject_empty_title():
    tm = TaskManager()
    with pytest.raises(EmptyTitleError):
        tm.add_task("", "Sem título")
    with pytest.raises(EmptyTitleError):
        tm.add_task("   ", "Apenas espaços")
