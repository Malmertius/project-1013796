from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return "Hello!"

@app.route("/movies")
def movies():
    names = ["Alien", "Up", "Heat"]
    return render_template("index.html", movies=names)

@app.route("/about")
def about():
    return "This is the about page."