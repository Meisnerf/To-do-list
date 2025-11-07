from __future__ import annotations

from typing import List

from .models import Tarefa


class TaskManager:
    def __init__(self) -> None:
        self._tarefas: List[Tarefa] = []

    def adicionar_tarefa(self, titulo: str, descricao: str = "") -> Tarefa:
        tarefa = Tarefa(titulo=titulo, descricao=descricao, concluida=False)
        self._tarefas.append(tarefa)
        return tarefa

    def listar_tarefas(self) -> List[Tarefa]:
        return list(self._tarefas)

