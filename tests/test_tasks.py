import requests
import pytest

class TestListarTarefas:
    def test_retorna_lista(self, base_url):
        res = requests.get(f"{base_url}/tasks")
        assert res.status_code == 200
        assert isinstance(res.json(), list)

class TestCriarTarefa:
    def test_cria_com_sucesso(self, base_url):
        payload = {"titulo": "Nova Tarefa", "status": "pendente"}
        res = requests.post(f"{base_url}/tasks", json=payload)
        assert res.status_code == 201
        data = res.json()
        assert data["titulo"] == "Nova Tarefa"
        assert data["status"] == "pendente"
        assert "id" in data
        # cleanup
        requests.delete(f"{base_url}/tasks/{data['id']}")

    def test_rejeita_sem_titulo(self, base_url):
        res = requests.post(f"{base_url}/tasks", json={"status": "pendente"})
        assert res.status_code == 422

    def test_status_invalido(self, base_url):
        res = requests.post(f"{base_url}/tasks", json={"titulo": "X", "status": "invalido"})
        assert res.status_code == 422

class TestBuscarTarefa:
    def test_busca_por_id(self, base_url, task_criada):
        res = requests.get(f"{base_url}/tasks/{task_criada['id']}")
        assert res.status_code == 200
        assert res.json()["id"] == task_criada["id"]

    def test_nao_encontrado(self, base_url):
        res = requests.get(f"{base_url}/tasks/999999")
        assert res.status_code == 404

class TestAtualizarTarefa:
    def test_atualiza_status(self, base_url, task_criada):
        res = requests.put(
            f"{base_url}/tasks/{task_criada['id']}",
            json={"status": "concluida"}
        )
        assert res.status_code == 200
        assert res.json()["status"] == "concluida"

    def test_atualiza_titulo(self, base_url, task_criada):
        res = requests.put(
            f"{base_url}/tasks/{task_criada['id']}",
            json={"titulo": "Titulo Atualizado"}
        )
        assert res.status_code == 200
        assert res.json()["titulo"] == "Titulo Atualizado"

class TestDeletarTarefa:
    def test_deleta_com_sucesso(self, base_url):
        # cria uma tarefa especifica para deletar
        res = requests.post(f"{base_url}/tasks", json={"titulo": "Para Deletar"})
        assert res.status_code == 201
        task_id = res.json()["id"]

        del_res = requests.delete(f"{base_url}/tasks/{task_id}")
        assert del_res.status_code == 200

        get_res = requests.get(f"{base_url}/tasks/{task_id}")
        assert get_res.status_code == 404

    def test_deleta_inexistente(self, base_url):
        res = requests.delete(f"{base_url}/tasks/999999")
        assert res.status_code == 404
