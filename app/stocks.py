# InvestIQ - Stock Data Management

import json 
from pathlib import Path

# Resolve the project directory independently of the ternminal's current working directory.

PROJECT_ROOT = Path(__file__).resolve().parent.parent

STOCKS_FILE = PROJECT_ROOT /"data"/"stocks.json"

def load_stocks():
    with open(STOCKS_FILE, "r",
              encoding="utf-8") as file:
        return json.load(file)

def get_all_stocks():
    return load_stocks()

def search_stock(symbol):
    stocks = load_stocks()
    return stocks.get(symbol.upper())

def calculate_percentage_change(price,previous_close):
    if previous_close == 0 :
        raise ValueError("Previous close cannot be zero")

    change = ((price-previous_close)/(previous_close))*100
    return round(change,2)

def search_stocks(query):
    stocks = load_stocks()
    results = {}

    for symbol, details in stocks.items():
        if query.lower() in symbol.lower() or query.lower() in details["company"].lower():
            results[symbol] = details

    return results

def get_stock_performance(symbol):
    stock = search_stock(symbol)

    if stock is None:
        return None

    return calculate_percentage_change(stock["price"], stock["previous_close"])

def get_gainers():
    stocks = load_stocks()
    gainers = {}

    for symbol, details in stocks.items():
        change = calculate_percentage_change(details["price"], details["previous_close"])
        if change > 0:
            gainers[symbol] = {
                **details,
                "change": change
            }

    return gainers

def get_losers():
    stocks = load_stocks()
    losers = {}

    for symbol, details in stocks.items():
        change = calculate_percentage_change(details["price"], details["previous_close"])
        if change < 0:
            losers[symbol] = {
                **details,
                "change": change
            }

    return losers

def sort_stocks_by_performance():
    stocks = get_all_stocks()
    sorted_stocks = sorted(stocks.items(), 
                           key=lambda item: calculate_percentage_change(
                               item[1]["price"], item[1]["previous_close"]), 
                               reverse=True)

    return sorted_stocks

