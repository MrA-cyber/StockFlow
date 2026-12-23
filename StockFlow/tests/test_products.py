
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_add_product():
    response = client.post(
        "/products",
        json={
            "id": 9001,
            "name": "Test Laptop",
            "price": 50000,
            "stock": 10
        }
    )

    assert response.status_code == 201


def test_search_product():
    client.post(
        "/products",
        json={
            "id": 9002,
            "name": "Test Mouse",
            "price": 500,
            "stock": 20
        }
    )

    response = client.get("/products/9002")

    assert response.status_code == 200
    assert response.json()["name"] == "Test Mouse"


def test_negative_stock_rejected():
    response = client.patch(
        "/products/9002/stock",
        json={"stock": -5}
    )

    assert response.status_code == 422
