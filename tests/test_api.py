from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json() == {"status": "ok"}


def test_index_serves_html():
    res = client.get("/")
    assert res.status_code == 200
    assert "text/html" in res.headers["content-type"]


def test_item_crud_roundtrip():
    created = client.post("/api/items", json={"name": "test-item"})
    assert created.status_code == 201
    item_id = created.json()["id"]

    listing = client.get("/api/items")
    assert listing.status_code == 200
    assert any(i["id"] == item_id for i in listing.json())

    deleted = client.delete(f"/api/items/{item_id}")
    assert deleted.status_code == 204
    assert client.delete(f"/api/items/{item_id}").status_code == 404


def test_create_item_rejects_blank_name():
    res = client.post("/api/items", json={"name": ""})
    assert res.status_code == 422
