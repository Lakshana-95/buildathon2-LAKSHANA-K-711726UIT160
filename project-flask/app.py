"
"""
My Buildathon 2 project - My Personal Website

Run using: python app.py
"""

from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

items = []

@app.route("/")
def home():
    return render_template("index.html", items=items)

@app.route("/add", methods=["POST"])
def add():
    item = request.form.get("item", "").strip()

    if item:
        items.append(item)

    return redirect(url_for("home"))

@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(debug=True, port=8000)
