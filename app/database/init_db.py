from app.database.connection import Base, engine
from app.models.stock import Stock

Base.metadata.create_all(bind=engine)

print("Database tables created successfully.")