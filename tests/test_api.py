from fastapi.testclient import TestClient
from zorbyn.api import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_hyderabad_area():
    response = client.get("/api/v1/area/hyderabad")
    assert response.status_code == 200
    assert response.json()["name"] == "Hyderabad"
