from sqlalchemy.orm import Session
from app.database.connection import SessionLocal
from app.models.stock import Stock
from app.stocks import get_all_stocks

def seed_stocks():
    db: Session = SessionLocal()
    try:
        stocks = get_all_stocks()

        for symbol, stock_data in stocks.items():
            stock = Stock(
                symbol=symbol,
                company=stock_data["company"],
                exchange=stock_data["exchange"],
                price=stock_data["price"],
                previous_close=stock_data["previous_close"],
            )
            db.add(stock)
        db.commit()
        print("Stocks data imported successfully.")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()

if __name__ == "__main__":
    seed_stocks()