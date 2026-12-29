import sqlite3

connection = sqlite3.connect("shop.db")

suppliers = [
    ("Mark Deniz", "mdeniz@outlook.com"),
    ("Clara Jhonson", "clara@outlook.com"),
]

connection.executemany(
    "INSERT INTO suppliers (supplier_name, contact) VALUES (?, ?)",
    suppliers
)

products = [
    ("Laptop", 1, 1200.00, 100),
    ("Smartphone", 2, 800.00, 250),
    ("Tablet", 1, 560.00, 75),
    ("Smart TV", 2, 2200.00, 45)    
]

connection.executemany(
    "INSERT INTO products (product_name, supplier_id, price, starting_stock) VALUES (?, ?, ?, ?)",
    products
)

sales = [
    (1, 1200.00, "2026-12-24", 2),
    (2, 800.00, "2026-10-24", 3),
    (4, 2200.00, "2026-12-25", 2),
    (3, 560.00, "2026-12-25", 4),
    (3, 560.00, "2026-12-27", 2),
    (1, 1200.00, "2026-12-28", 5),
    (4, 2200.00, "2026-12-28", 1)
]

connection.executemany(
    "INSERT INTO sales (product_id, sale_price, sale_date, quantity) VALUES (?, ?, ?, ?)",
    sales
)
connection.commit()

rows = connection.execute("SELECT * FROM sales").fetchall()
for row in rows:
    print(row)

connection.close()