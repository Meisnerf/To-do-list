from dataclasses import dataclass


@dataclass
class Tarefa:
    titulo: str
    descricao: str = ""
    concluida: bool = False

