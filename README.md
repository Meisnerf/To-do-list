# To-Do List (TDD)

Projeto desenvolvido com TDD (RED → GREEN → REFACTOR).

## Projeto escolhido
- Gerenciador de Tarefas (To-Do List)

## Funcionalidades
- Adicionar tarefa (título e descrição)
- Listar tarefas
- Concluir tarefa
- Remover tarefa
- Restrições: não permite título vazio ou duplicado

## Ferramenta de teste
- Pytest

## Como executar os testes
1. Ative o ambiente virtual já existente:
   - PowerShell: `./To-do-list/Scripts/Activate.ps1`
   - CMD: `To-do-list\Scripts\activate.bat`
2. Execute os testes:
   - `pytest`
   - ou diretamente: `./To-do-list/Scripts/pytest.exe`

## Estrutura
```
src/
  todo/
    __init__.py
    models.py
    task_manager.py
tests/
  test_task_manager.py
pytest.ini
```

## Experiência com TDD
O desenvolvimento foi feito em pequenos ciclos:
1. RED: criar o teste que falha (ex.: adicionar tarefa)
2. GREEN: implementar o mínimo para passar no teste
3. REFACTOR: melhorar o código mantendo os testes passando

Isso levou a commits pequenos e descritivos, garantindo evolução
incremental e segurança nas mudanças.

