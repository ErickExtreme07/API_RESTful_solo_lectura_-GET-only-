from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_read_main():
    response = client.get("/")
    assert response.status_code == 200
    assert "Panamá" in response.json()["mensaje"]

def test_get_vacunas():
    response = client.get("/vacunas")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_anio_invalido():
    response = client.get("/vacunas/1800")
    assert response.status_code == 404
