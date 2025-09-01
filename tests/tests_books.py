from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_create_book_success():
    response = client.post("/books/", json={
        "isbn": "1111",
        "title": "El Quijote",
        "author": "Cervantes"
    })
    assert response.status_code == 200
    assert response.json()["title"] == "El Quijote"

def test_create_book_duplicate_isbn():
    client.post("/books/", json={
        "isbn": "2222",
        "title": "Duplicado",
        "author": "Autor"
    })
    response = client.post("/books/", json={
        "isbn": "2222",
        "title": "Duplicado 2",
        "author": "Autor"
    })
    assert response.status_code == 400
    assert response.json()["detail"] == "ISBN duplicado"

def test_get_book_not_found():
    response = client.get("/books/9999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Libro no encontrado"
