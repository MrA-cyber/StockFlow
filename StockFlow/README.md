
# StockFlow

Inventory and Order Management System built using Python.

## Technologies
- Python
- FastAPI
- SQLite
- SQL
- Pydantic
- pytest

## Features
- Add products
- Display products
- Search products
- Update inventory
- Place customer orders
- Automatically reduce stock
- Prevent overselling
- Validate product information

## Installation

Clone the repository:

git clone YOUR_GITHUB_REPOSITORY_URL

Install dependencies:

pip install -r requirements.txt

Run the application:

uvicorn app.main:app --reload

Open API documentation:

http://127.0.0.1:8000/docs

## Run tests

pytest -v
