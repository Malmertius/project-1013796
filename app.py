from helpers import check_sale, check_product, get_db, rank_by_sales
from flask import Flask, render_template, request, redirect, url_for, abort
from datetime import date

app = Flask(__name__)

@app.route("/")
def index():
    db = get_db()
    count = db.execute("SELECT COUNT(*) FROM products").fetchone()[0]
    db.close()
    return render_template("home.html", product_count=count)

@app.route("/products")
def products():
    db = get_db()
    rows = db.execute("SELECT * FROM products").fetchall()
    db.close()
    return render_template("products.html", products=rows)

@app.route("/products/add", methods=["GET", "POST"])
def add_product():
    db = get_db()
    suppliers = db.execute("SELECT * FROM suppliers").fetchall()
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        price_text = request.form.get("price", "")
        stock_text = request.form.get("stock", "")
        supplier_id = request.form.get("supplier_id", "")

        error = check_product(name, price_text, stock_text, supplier_id)
        if error:
            db.close()
            return render_template("add_product.html", error=error, name=name, price=price_text, stock=stock_text, suppliers=suppliers)
        
        supplier = db.execute("SELECT id FROM suppliers WHERE id = ?", (supplier_id,)).fetchone()
        if supplier is None:
            db.close()
            return render_template("add_product.html", error="Please choose a valid supplier.", name=name, price=price_text, stock=stock_text, suppliers=suppliers)
        
        db.execute("INSERT INTO products (product_name, price, starting_stock, supplier_id) VALUES (?, ?, ?, ?)", (name, float(price_text), int(stock_text), int(supplier_id)))
        db.commit()
        db.close()
        return redirect(url_for("products"))
    db.close()
    return render_template("add_product.html", suppliers=suppliers)

@app.route("/products/<int:product_id>/delete", methods=["POST"])
def delete_product(product_id):
    db = get_db()
    db.execute("DELETE FROM sales WHERE product_id = ?", (product_id,))
    db.execute("DELETE FROM products WHERE id = ?", (product_id,))
    db.commit()
    db.close()
    return redirect(url_for("products"))

@app.route("/products/<int:product_id>/edit", methods=["GET", "POST"])
def edit_product(product_id):
    db = get_db()
    product = db.execute("SELECT * FROM products WHERE id = ?", (product_id,)).fetchone()
    if product is None:
        db.close()
        abort(404)
    
    suppliers = db.execute("SELECT * FROM suppliers").fetchall()

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        price_text = request.form.get("price", "")
        stock_text = request.form.get("stock", "")
        supplier_id = request.form.get("supplier_id", "")

        error = check_product(name, price_text, stock_text, supplier_id)
        if error:
            db.close()
            return render_template("edit_product.html", error=error, product=product, suppliers=suppliers)

        supplier = db.execute("SELECT id FROM suppliers WHERE id = ?", (supplier_id,)).fetchone()
        if supplier is None:
            db.close()
            return render_template("edit_product.html", error="Please choose a valid supplier.", product=product, suppliers=suppliers)

        db.execute("UPDATE products SET product_name = ?, price = ?, starting_stock = ?, supplier_id = ? WHERE id = ?", (name, float(price_text), int(stock_text), int(supplier_id), product_id))
        db.commit()
        db.close()
        return redirect(url_for("products"))
    
    db.close()
    return render_template("edit_product.html", product=product, suppliers=suppliers)

@app.route("/sales/add", methods=["GET", "POST"])
def add_sale():
    db = get_db()
    products = db.execute("SELECT * FROM products").fetchall()

    if request.method == "POST":
        product_id = request.form.get("product_id", "")
        quantity_text = request.form.get("quantity", "")

        error = check_sale(product_id, quantity_text)
        if error:
            db.close()
            return render_template("add_sale.html", error=error, products=products)

        product = db.execute("SELECT * FROM products WHERE id = ?", (product_id,)).fetchone()
        if product is None:
            db.close()
            return render_template("add_sale.html", error="Please choose a valid product.", products=products)

        row = db.execute("""SELECT products.starting_stock - COALESCE(SUM(sales.quantity), 0) AS remaining FROM products LEFT JOIN sales ON sales.product_id = products.id WHERE products.id = ? GROUP BY products.id """, (product["id"],)).fetchone() 
        if int(quantity_text) > row["remaining"]:
            db.close()
            return render_template("add_sale.html", error=f"Only {row['remaining']} left in stock.", products=products)

        db.execute( "INSERT INTO sales (product_id, sale_price, sale_date, quantity) VALUES (?, ?, ?, ?)", (product["id"], product["price"], date.today().isoformat(), int(quantity_text)))
        db.commit()
        db.close()
        return redirect(url_for("sales"))

    db.close()
    return render_template("add_sale.html", products=products)

@app.route("/sales")
def sales():
    db = get_db()
    rows = db.execute("""
        SELECT sales.id, products.product_name, sales.quantity, sales.sale_price, sales.sale_date
        FROM sales
        JOIN products ON sales.product_id = products.id
        ORDER BY sales.sale_date DESC
    """).fetchall()
    db.close()
    return render_template("sales.html", sales=rows)

@app.route("/best-sellers")
def best_sellers():
    db = get_db()
    rows = db.execute("""
        SELECT products.product_name, SUM(sales.quantity)
        FROM sales
        JOIN products ON sales.product_id = products.id
        GROUP BY products.id
    """).fetchall()
    db.close()

    items = []
    for row in rows:
        items.append((row[0], row[1]))

    ranked = rank_by_sales(items)
    return render_template("best_sellers.html", ranked=ranked)