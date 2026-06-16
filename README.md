# QA Test Suite

Suite de testes de integracao/API construida com **Python + pytest + requests**.
Testa a Task Manager API e a Pokedex API de ponta a ponta.

## Tecnologias

- Python 3.11+
- Pytest
- Requests
- Pytest-HTML (relatorio de testes)

## Como usar

```bash
pip install -r requirements.txt

# Subir as APIs antes (task-manager-api e pokedex-api)

# Rodar todos os testes
pytest

# Rodar com relatorio HTML
pytest --html=report.html --self-contained-html

# Rodar apenas os testes de tasks
pytest tests/test_tasks.py -v
```

## Cobertura dos Testes

### Task Manager API
- Health check
- Listar tarefas
- Criar tarefa (sucesso, sem titulo, status invalido)
- Buscar por ID (sucesso e 404)
- Atualizar (status e titulo)
- Deletar (sucesso, 404)

### Pokedex API
- Busca por nome
- Pokemon inexistente
- Cadeia de evolucao
- Listagem por tipo

## Estrutura

```
qa-test-suite/
├── tests/
│   ├── conftest.py           # Fixtures compartilhados
│   ├── test_health.py
│   ├── test_tasks.py         # Suite completa de tasks
│   └── test_pokedex.py       # Suite da Pokedex
├── fixtures/
│   └── tasks.json            # Dados de exemplo
└── pytest.ini
```
