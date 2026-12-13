
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    food = ""
    meal = ""

    if request.method == "POST":
        food = request.form["food"]
        meal = request.form["meal"]

    return render_template("food.html", food=food, meal=meal)

if __name__ == "__main__":
    app.run(debug=True, port=8000)
