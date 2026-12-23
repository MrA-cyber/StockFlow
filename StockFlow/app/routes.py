
import sqlite3

from fastapi import APIRouter, HTTPException

from .database import get_connection
from .models import ProductCreate, StockUpdate, OrderCreate


router = APIRouter()


# 1. Add a product

@router.post("/products", status_code=201)
def add_product(product: ProductCreate):

    connection = get_connection()

    try:
        connection.execute(
            """
            INSERT INTO products (id, name, price, stock)
            VALUES (?, ?, ?, ?)
            """,
            (product.id, product.name, product.price, product.stock)
        )

        connection.commit()

        return {"message": "Product added successfully"}

    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=409,
            detail="Product ID already exists"
        )

    finally:
        connection.close()


# 2. Display all products

@router.get("/products")
def display_products():

    connection = get_connection()

    try:
        products = connection.execute(
            "SELECT * FROM products"
        ).fetchall()

        return [dict(product) for product in products]

    finally:
        connection.close()


# 3. Search for a product

@router.get("/products/{product_id}")
def search_product(product_id: int):

    connection = get_connection()

    try:
        product = connection.execute(
            "SELECT * FROM products WHERE id = ?",
            (product_id,)
        ).fetchone()

        if product is None:
            raise HTTPException(
                status_code=404,
                detail="Product not found"
            )

        return dict(product)

    finally:
        connection.close()


# 4. Update stock

@router.patch("/products/{product_id}/stock")
def update_stock(product_id: int, data: StockUpdate):

    connection = get_connection()

    try:
        cursor = connection.execute(
            "UPDATE products SET stock = ? WHERE id = ?",
            (data.stock, product_id)
        )

        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=404,
                detail="Product not found"
            )

        connection.commit()

        return {"message": "Stock updated successfully"}

    finally:
        connection.close()


# 5. Place an order

@router.post("/orders", status_code=201)
def place_order(order: OrderCreate):

    connection = get_connection()

    try:
        connection.execute("BEGIN IMMEDIATE")

        product = connection.execute(
            "SELECT * FROM products WHERE id = ?",
            (order.product_id,)
        ).fetchone()

        if product is None:
            raise HTTPException(
                status_code=404,
                detail="Product not found"
            )

        if product["stock"] < order.quantity:
            raise HTTPException(
                status_code=400,
                detail="Insufficient stock"
            )

        total = product["price"] * order.quantity

        connection.execute(
            """
            UPDATE products
            SET stock = stock - ?
            WHERE id = ?
            """,
            (order.quantity, order.product_id)
        )

        cursor = connection.execute(
            """
            INSERT INTO orders (product_id, quantity, total_price)
            VALUES (?, ?, ?)
            """,
            (order.product_id, order.quantity, total)
        )

        connection.commit()

        return {
            "message": "Order placed successfully",
            "order_id": cursor.lastrowid,
            "quantity": order.quantity,
            "total_price": total
        }

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


# 6. Display all orders

@router.get("/orders")
def display_orders():

    connection = get_connection()

    try:
        orders = connection.execute(
            "SELECT * FROM orders"
        ).fetchall()

        return [dict(order) for order in orders]

    finally:
        connection.close()
