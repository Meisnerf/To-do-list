from todo.task_manager import TaskManager


def test_add_task_success():
    tm = TaskManager()
    tm.add_task("Pagar contas", "Pagar água e luz")
    task = tm.get_task("Pagar contas")
    assert task.title == "Pagar contas"
    assert task.description == "Pagar água e luz"
    assert task.completed is False

