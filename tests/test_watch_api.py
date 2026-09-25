from fastapi.testclient import TestClient

from zorbyn.api import app

client = TestClient(app)


def test_watch_requires_registered_asset():
    assert client.get("/api/v1/watch/not-real").status_code == 404


def test_watch_returns_passport_state():
    created = client.post(
        "/api/v1/assets",
        json={
            "name": "watch site",
            "geometry": {"type": "Point", "coordinates": [78.40, 17.30]},
        },
    )
    assert created.status_code == 201
    asset_id = created.json()["asset_id"]

    response = client.get(f"/api/v1/watch/{asset_id}")
    assert response.status_code == 200
    assert response.json()["status"] == "awaiting_observations"
    assert response.json()["observations"] == []
