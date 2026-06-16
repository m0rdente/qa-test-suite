import requests

POKEDEX_URL = "http://localhost:8001"

class TestPokedex:
    def test_busca_pikachu(self):
        res = requests.get(f"{POKEDEX_URL}/pokemon/pikachu", timeout=30)
        assert res.status_code == 200
        data = res.json()
        assert data["nome"] == "pikachu"
        assert any(t["nome"] == "electric" for t in data["tipos"])
        assert data["id"] == 25

    def test_pokemon_inexistente(self):
        res = requests.get(f"{POKEDEX_URL}/pokemon/naoexiste123", timeout=30)
        assert res.status_code == 404

    def test_evolucoes_charmander(self):
        res = requests.get(f"{POKEDEX_URL}/pokemon/charmander/evolucoes", timeout=30)
        assert res.status_code == 200
        data = res.json()
        nomes = [e["nome"] for e in data["evolucoes"]]
        assert "charmeleon" in nomes
        assert "charizard" in nomes

    def test_tipo_fire(self):
        res = requests.get(f"{POKEDEX_URL}/pokemon/tipos/fire", timeout=30)
        assert res.status_code == 200
        data = res.json()
        assert data["tipo"] == "fire"
        assert data["total"] > 0
        assert isinstance(data["pokemons"], list)