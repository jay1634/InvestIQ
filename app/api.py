from fastapi import FastAPI, HTTPException, Depends, Query , Path
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.models.stock import Stock
from app.schemas.stocks import StockDetails, StockPerformance, StockRecord
# from app.stocks import ( get_all_stocks,
#                         search_stock,
#                         calculate_percentage_change,
#                         search_stocks,
#                         get_stock_performance,
#                         get_gainers,
#                         get_losers,
#                         sort_stocks_by_performance,
# )

app = FastAPI(
    title="InvestIQ API", 
    description="Investment Research Platform of Indian Equities", 
    version="1.0.0"
    )

def calculate_change(price: float, previous_close: float) -> float:
    if previous_close == 0:
        return 0.0
    return round(((price - previous_close) / previous_close) * 100, 2)


@app.get("/")
def home():
    return {
        "message": "Welcome to InvestIQ API",
        "status" : "running"
    }

@app.get("/stocks",
response_model=list[StockRecord])
def get_stocks(db: Session = Depends(get_db)):
    return db.query(Stock).order_by(Stock.symbol).all()

@app.get("/stocks/search",
response_model=list[StockRecord])
def search_stocks(
    q: str = Query(min_length=1, max_length=50),
    db: Session = Depends(get_db)
):
    stocks = db.query(Stock).filter(
        (Stock.symbol.ilike(f"%{q}%")) |
        (Stock.company.ilike(f"%{q}%"))
    ).order_by(Stock.symbol).all()

    if not stocks:
        raise HTTPException(status_code=404, detail="No stocks found matching the query")

    return stocks

@app.get("/stocks/gainers",
         response_model=list[StockPerformance])
def gainers(db: Session = Depends(get_db)):
    stocks = db.query(Stock).all()
    gainers = []

    for stock in stocks:
        change = calculate_change(stock.price, stock.previous_close)
        if change > 0:
            gainers.append({
                "symbol": stock.symbol,
                "company": stock.company,
                "exchange": stock.exchange,
                "price": stock.price,
                "previous_close": stock.previous_close,
                "change": change
                })
        return sorted(gainers, key=lambda x: x["change"], reverse=True)

@app.get("/stocks/losers", 
         response_model=list[StockPerformance])
def losers(db: Session = Depends(get_db)):
    stocks = db.query(Stock).all()
    losers = []

    for stock in stocks:
        change = calculate_change(stock.price, stock.previous_close)
        if change < 0:
            losers.append({
                "symbol": stock.symbol,
                "company": stock.company,
                "exchange": stock.exchange,
                "price": stock.price,
                "previous_close": stock.previous_close,
                "change": change
                })
    return sorted(losers, key=lambda x: x["change"], reverse=False)

@app.get("/stocks/rankings",
         response_model=list[StockDetails])
def stock_rankings(db: Session = Depends(get_db)):
    stocks = db.query(Stock).all()
    rankings = []

    for stock in stocks:
        change = calculate_change(stock.price, stock.previous_close)
        rankings.append({
            "symbol": stock.symbol,
            "company": stock.company,
            "exchange": stock.exchange,
            "price": stock.price,
            "previous_close": stock.previous_close,
            "percentage_change": calculate_change(stock.price, stock.previous_close)
        })

    return sorted(rankings, key=lambda x: x["percentage_change"], reverse=True)

@app.get("/stocks/{symbol}",
         response_model=StockDetails)
def get_stock(
    symbol: str = Path(min_length=1, max_length=20),
    db: Session = Depends(get_db)
):
    stock = db.query(Stock).filter(Stock.symbol == symbol).first()

    if not stock:
        raise HTTPException(status_code=404, detail="Stock not found")

    return {
        "symbol": stock.symbol,
        "company": stock.company,
        "exchange": stock.exchange,
        "price": stock.price,
        "previous_close": stock.previous_close,
        "percentage_change": calculate_change(stock.price, stock.previous_close)
    }
