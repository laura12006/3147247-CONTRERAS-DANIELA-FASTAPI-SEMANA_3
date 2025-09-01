from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_create_category():
    response = client.post("/categories/", json={
        "id": 1,
        "name": "Ficción"
    })
    assert response.status_code == 200
    assert response.json()["name"] == "Ficción"

def test_get_category_not_found():
    response = client.get("/categories/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Categoría no encontrada"

def test_list_categories():
    client.post("/categories/", json={"id": 2, "name": "Historia"})
    response = client.get("/categories/")
    assert response.status_code == 200
    assert any(cat["name"] == "Historia" for cat in response.json())
