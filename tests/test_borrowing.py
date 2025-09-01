from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_borrow_book_success():
    client.post("/books/", json={
        "isbn": "3333",
        "title": "Libro Préstamo",
        "author": "Autor"
    })
    response = client.post("/books/3333/borrow")
    assert response.status_code == 200
    assert response.json()["message"] == "Libro prestado"

def test_borrow_book_not_available():
    client.post("/books/", json={
        "isbn": "4444",
        "title": "No disponible",
        "author": "Autor"
    })
    client.post("/books/4444/borrow")  # primer préstamo
    response = client.post("/books/4444/borrow")  # segundo préstamo
    assert response.status_code == 400
    assert response.json()["detail"] == "El libro no está disponible"

def test_borrow_book_not_found():
    response = client.post("/books/9999/borrow")
    assert response.status_code == 404
    assert response.json()["detail"] == "Libro no encontrado"