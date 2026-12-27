from fastapi import FastAPI, HTTPException

from app.stocks import ( get_all_stocks,
                        search_stock,
                        calculate_percentage_change,
                        search_stocks,
                        get_stock_performance,
                        get_gainers,
                        get_losers,
                        sort_stocks_by_performance,
)

app = FastAPI(
    title="InvestIQ API", 
    description="Investment Research Platform of Indian Equities", 
    version="1.0.0"
    )

@app.get("/")
def home():
    return {
        "message": "Welcome to InvestIQ API",
        "status" : "running"
    }

@app.get("/stocks")
def all_stocks():
    return get_all_stocks()

@app.get("/stocks/search")
def search_company(q:str):
    results = search_stocks(q)
    if not results:
        raise HTTPException(status_code=404, detail="No stocks found")
    return results

@app.get("/stocks/gainers")
def gainers():
    return get_gainers()

@app.get("/stocks/losers")
def losers():
    return get_losers()

@app.get("/stocks/rankings")
def stock_rankings():
    results = sort_stocks_by_performance()

    return [
        
        {
            "symbol": symbol,
            "company": details["company"],
            "price": details["price"],
            "previous_close": details["previous_close"],
            "change": calculate_percentage_change(details["price"], details["previous_close"])
        }
        for symbol, details in results
    ]

@app.get("/stocks/{symbol}")
def stock_details(symbol:str):
    stock = search_stock(symbol)

    if stock is None:
        raise HTTPException(status_code=404, detail="Stock not found")

    change = calculate_percentage_change(stock["price"],stock["previous_close"])

    return {
        "symbol": symbol,
        "company": stock["company"],
        "exchange": stock["exchange"],
        "price": stock["price"],
        "previous_close": stock["previous_close"],
        "change": change
    }

