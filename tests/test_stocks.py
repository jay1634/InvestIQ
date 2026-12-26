import pytest

from app.stocks import (
    load_stocks,
    get_all_stocks,
    search_stock,
    calculate_percentage_change
)

def test_load_stocks():
    stocks = load_stocks()
    assert isinstance(stocks, dict)
    assert len(stocks) > 0

def test_search_stock_found():
    stock = search_stock("ITC")
    assert stock is not None
    assert stock["company"] == "ITC Limited"

def test_get_all_stocks():
    stocks = get_all_stocks()
    assert "ITC" in stocks

def test_calculate_percentage_change():
    price = 150
    previous_close = 100
    expected_change = 50.0
    assert calculate_percentage_change(price, previous_close) == expected_change

def test_calculate_percentage_change_zero_previous_close():
    price = 150
    previous_close = 0
    with pytest.raises(ValueError):
        calculate_percentage_change(price, previous_close)

def test_search_stock_not_found():
    stock = search_stock("INVALID")
    assert stock is None

def test_search_stock_case_insensitive():
    stock = search_stock("itc")
    assert stock is not None
    assert stock["company"] == "ITC Limited"