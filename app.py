from flask import Flask, render_template
from helpers import get_db

app = Flask(__name__)

@app.route("/")
def index():
    return "Hello!"

@app.route("/products")
def products():
    db = get_db()
    rows = db.execute("SELECT * FROM products").fetchall()
    db.close()
    return render_template("products.html", products=rows)

@app.route("/movies")
def movies():
    names = ["Alien", "Up", "Heat"]
    return render_template("index.html", movies=names)

@app.route("/about")
def about():
    return "This is the about page."