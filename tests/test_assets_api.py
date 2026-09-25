from fastapi.testclient import TestClient

from zorbyn.api import app

client = TestClient(app)


def test_create_and_fetch_asset():
    response = client.post(
        "/api/v1/assets",
        json={
            "name": "Hyderabad pilot site",
            "asset_type": "property",
            "geometry": {
                "type": "Polygon",
                "coordinates": [[[78.40, 17.30], [78.41, 17.30], [78.41, 17.31], [78.40, 17.31], [78.40, 17.30]]],
            },
        },
    )
    assert response.status_code == 201
    asset = response.json()
    assert asset["name"] == "Hyderabad pilot site"
    assert asset["observations"] == 0

    fetched = client.get(f"/api/v1/assets/{asset['asset_id']}")
    assert fetched.status_code == 200
    assert fetched.json()["asset_id"] == asset["asset_id"]


def test_missing_asset_returns_404():
    assert client.get("/api/v1/assets/not-real").status_code == 404


def test_invalid_geometry_returns_422():
    response = client.post(
        "/api/v1/assets",
        json={"name": "bad", "geometry": {"type": "Polygon", "coordinates": []}},
    )
    assert response.status_code == 422
