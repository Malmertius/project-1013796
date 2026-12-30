import sqlite3
import math

def get_db():
    connection = sqlite3.connect("shop.db")
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection

def rank_by_sales(items):
    n = len(items)
    for i in range(n - 1):
        best = i
        for x in range(i + 1, n):
            if items[x][1] > items[best][1]:
                best = x
        items[i], items[best] = items[best], items[i]
    return items

def check_product(name, price_text, stock_text, supplier_id):
    if not name:
        return "Name is required."
    try:
        price = float(price_text)
    except ValueError:
        return "Price must be a number."
    if price <= 0:
        return "Price must be above zero."
    try:
        stock = int(stock_text)
    except ValueError:
        return "Stock must be a whole number."
    if stock < 0:
        return "Stock must be a non-negative number."
    try:
        stock = math.isfinite(stock)
    except (ValueError, TypeError):
        return "Stock must be a finite number."
    if not supplier_id:
        return "Supplier is required."
    return None