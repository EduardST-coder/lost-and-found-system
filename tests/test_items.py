from fastapi.testclient import TestClient

from app.main import app
from app.storage import storage

client = TestClient(app)


def test_created_item_is_readable_back():
    storage.clear()

    created = client.post("/items", json={"title": "Перший запис"})
    assert created.status_code == 201
    item_id = created.json()["id"]

    assert client.get("/items").json() != []
    assert client.get(f"/items/{item_id}").json()["title"] == "Перший запис"


def test_update_item():
    storage.clear()

    created = client.post("/items", json={"title": "Старий запис"})
    item_id = created.json()["id"]

    response = client.put(
        f"/items/{item_id}",
        json={
            "title": "Оновлений запис",
            "description": "Нова інформація",
            "status": "in_progress",
        },
    )

    assert response.status_code == 200
    assert response.json()["id"] == item_id
    assert response.json()["title"] == "Оновлений запис"
    assert response.json()["description"] == "Нова інформація"
    assert response.json()["status"] == "in_progress"


def test_update_nonexistent_item():
    storage.clear()

    response = client.put(
        "/items/999",
        json={"title": "Неіснуючий запис"},
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Запис не знайдено"
