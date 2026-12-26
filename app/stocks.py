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
        raise ValueError("Previous close cannot br zero")

    
    change = ((price-previous_close)/(previous_close))*100
    return round(change,2)
