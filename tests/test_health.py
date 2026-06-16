import requests

def test_health_check(base_url):
    res = requests.get(f"{base_url}/")
    assert res.status_code == 200
    data = res.json()
    assert data["status"] == "ok"
