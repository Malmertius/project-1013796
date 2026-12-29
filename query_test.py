import sqlite3

connection = sqlite3.connect("shop.db")

rows = connection.execute(
    "SELECT products.product_name, SUM(sales.quantity) FROM sales JOIN products on sales.product_id =products.id GROUP BY products.id").fetchall()

for product_name, total in rows:
    print(product_name, total)

connection.close()
