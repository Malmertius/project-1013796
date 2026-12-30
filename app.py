from flask import Flask, render_template
from helpers import get_db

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