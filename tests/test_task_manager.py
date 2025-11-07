import pytest


def test_adiciona_tarefa_cria_pendente_e_listavel():
    # RED: ainda não existe implementação de TaskManager
    from todo.task_manager import TaskManager  # noqa: F401

    tm = TaskManager()
    tarefa = tm.adicionar_tarefa(
        "Estudar TDD", "Ler sobre RED-GREEN-REFACTOR"
    )

    assert tarefa.titulo == "Estudar TDD"
    assert tarefa.descricao == "Ler sobre RED-GREEN-REFACTOR"
    assert tarefa.concluida is False

    lista = tm.listar_tarefas()
    assert len(lista) == 1
    assert lista[0].titulo == "Estudar TDD"


def test_nao_permite_titulo_vazio_ou_espacos():
    from todo.task_manager import TaskManager

    tm = TaskManager()
    with pytest.raises(ValueError):
        tm.adicionar_tarefa("")
    with pytest.raises(ValueError):
        tm.adicionar_tarefa("   ")


def test_nao_permite_titulos_duplicados():
    from todo.task_manager import TaskManager

    tm = TaskManager()
        tm.adicionar_tarefa("Estudar TDD")
    with pytest.raises(ValueError):
        tm.adicionar_tarefa("Estudar TDD")


def test_concluir_tarefa_por_titulo():
    from todo.task_manager import TaskManager

    tm = TaskManager()
    tm.adicionar_tarefa("Estudar TDD")
    tm.concluir_tarefa("Estudar TDD")

    tarefa = tm.listar_tarefas()[0]
    assert tarefa.concluida is True

    with pytest.raises(KeyError):
        tm.concluir_tarefa("Inexistente")


def test_remover_tarefa_por_titulo():
    from todo.task_manager import TaskManager

    tm = TaskManager()
    tm.adicionar_tarefa("Estudar TDD")
    tm.remover_tarefa("Estudar TDD")

    assert tm.listar_tarefas() == []
    with pytest.raises(KeyError):
        tm.remover_tarefa("Inexistente")
