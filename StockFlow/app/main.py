
from fastapi import FastAPI

from .database import init_db
from .routes import router


init_db()

app = FastAPI(
    title="StockFlow",
    description="Inventory and Order Management System",
    version="1.0.0"
)

app.include_router(router)


@app.get("/")
def home():
    return {
        "message": "Welcome to StockFlow!",
        "status": "Running"
    }
