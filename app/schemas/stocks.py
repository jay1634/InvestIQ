from pydantic import BaseModel, Field

class StockRecord(BaseModel):
    company: str
    exchange: str
    price: float = Field(ge=0)
    previous_close: float = Field(ge=0)

class StockDetails(StockRecord):
    symbol: str
    percentage_change: float

class StockPerformance(BaseModel):
    change: float