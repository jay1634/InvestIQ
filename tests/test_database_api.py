from fastapi.testclient import TestClient

from app.api import app

client = TestClient(app)


def test_get_stocks_from_database():
    response = client.get("/stocks")

    assert response.status_code == 200

    stocks = response.json()

    assert isinstance(stocks, list)
    assert len(stocks) >= 5


def test_get_reliance_from_database():
    response = client.get("/stocks/RELIANCE")

    assert response.status_code == 200

    data = response.json()

    assert data["symbol"] == "RELIANCE"
    assert "company" in data
    assert "percentage_change" in data


def test_search_stock_from_database():
    response = client.get("/stocks/search?q=bank")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_nonexistent_stock():
    response = client.get("/stocks/INVALID123")

    assert response.status_code == 404