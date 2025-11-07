from __future__ import annotations

from typing import List

from .models import Tarefa


class TaskManager:
    def __init__(self) -> None:
        self._tarefas: List[Tarefa] = []

    def adicionar_tarefa(self, titulo: str, descricao: str = "") -> Tarefa:
        titulo_normalizado = (titulo or "").strip()
        if not titulo_normalizado:
            raise ValueError("título não pode ser vazio")

        if any(t.titulo == titulo_normalizado for t in self._tarefas):
            raise ValueError("título já cadastrado")

        tarefa = Tarefa(titulo=titulo_normalizado, descricao=descricao, concluida=False)
        self._tarefas.append(tarefa)
        return tarefa

    def listar_tarefas(self) -> List[Tarefa]:
        return list(self._tarefas)
