import pytest
import requests

BASE_URL = "http://localhost:8000"

@pytest.fixture(scope="session")
def base_url():
    return BASE_URL

@pytest.fixture
def task_criada(base_url):
    payload = {"titulo": "Tarefa de Teste", "descricao": "Criada pelo fixture", "status": "pendente"}
    res = requests.post(f"{base_url}/tasks", json=payload, timeout=10)
    assert res.status_code == 201
    task = res.json()
    yield task
    requests.delete(f"{base_url}/tasks/{task['id']}", timeout=10)