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

    def concluir_tarefa(self, titulo: str) -> None:
        encontrado = self._encontrar_por_titulo(titulo)
        if encontrado is None:
            raise KeyError("tarefa não encontrada")
        _, tarefa = encontrado
        tarefa.concluida = True

    def remover_tarefa(self, titulo: str) -> None:
        encontrado = self._encontrar_por_titulo(titulo)
        if encontrado is None:
            raise KeyError("tarefa não encontrada")
        idx, _ = encontrado
        self._tarefas.pop(idx)

    def _encontrar_por_titulo(self, titulo: str) -> tuple[int, Tarefa] | None:
        for idx, tarefa in enumerate(self._tarefas):
            if tarefa.titulo == titulo:
                return idx, tarefa
        return None
