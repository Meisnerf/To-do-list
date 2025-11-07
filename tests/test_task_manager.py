import pytest
from todo.task_manager import TaskManager
from todo.exceptions import EmptyTitleError, DuplicateTitleError, TaskNotFoundError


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


def test_add_task_reject_duplicate_title():
    tm = TaskManager()
    tm.add_task("Estudar", "POO")
    with pytest.raises(DuplicateTitleError):
        tm.add_task("Estudar", "Duplicado")


def test_list_tasks_returns_all():
    tm = TaskManager()
    tm.add_task("T1", "A")
    tm.add_task("T2", "B")
    titles = [t.title for t in tm.list_tasks()]
    assert set(titles) == {"T1", "T2"}


def test_complete_task_marks_completed():
    tm = TaskManager()
    tm.add_task("Exercícios", "Fazer 30 min")
    tm.complete_task("Exercícios")
    assert tm.get_task("Exercícios").completed is True


def test_remove_task_success():
    tm = TaskManager()
    tm.add_task("Ler", "Livro X")
    tm.remove_task("Ler")
    with pytest.raises(TaskNotFoundError):
        tm.get_task("Ler")


def test_get_task_not_found():
    tm = TaskManager()
    with pytest.raises(TaskNotFoundError):
        tm.get_task("Inexistente")
