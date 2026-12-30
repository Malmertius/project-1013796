from flask import Flask, render_template
from helpers import check_product, get_db
from flask import Flask, render_template, request, redirect, url_for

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