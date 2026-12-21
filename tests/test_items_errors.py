from fastapi.testclient import TestClient

from app.main import app
from app.storage import storage

client = TestClient(app)


def test_get_nonexistent_item_returns_404():
    storage.clear()

    response = client.get("/items/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Запис не знайдено"


def test_invalid_sort_field_returns_422():
    storage.clear()

    response = client.get("/items", params={"sort": "title"})

    assert response.status_code == 422
    assert response.json()["detail"] == "Сортувати можна лише за created_at"


def test_create_item_rejects_description_over_1000_characters():
    storage.clear()

    response = client.post(
        "/items",
        json={
            "title": "Тестовий запис",
            "description": "x" * 1001,
        },
    )

    assert response.status_code == 422
