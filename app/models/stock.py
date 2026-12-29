from sqlalchemy import Column, Integer, String, Float
from app.database.connection import Base

class Stock(Base):
    __tablename__ = "stocks"

    symbol = Column(String(20), primary_key=True, index=True)
    company = Column(String(150), nullable=False)
    exchange = Column(String(10), nullable=False)
    price = Column(Float, nullable=False)
    previous_close = Column(Float, nullable=False)

    def __repr__(self):
        return f"<Stock(symbol={self.symbol}, company={self.company})>"