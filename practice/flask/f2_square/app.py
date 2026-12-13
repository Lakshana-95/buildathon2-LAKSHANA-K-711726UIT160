
from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>Home</h1><a href='/square/7'>Square of 7</a>"


@app.route("/square/<int:n>")
def square(n):
    result = n * n
    return f"<h1>{n} × {n} = {result}</h1><a href='/'>Home</a>"


@app.route("/cube/<int:n>")
def cube(n):
    result = n * n * n
    return f"<h1>{n} × {n} × {n} = {result}</h1><a href='/'>Home</a>"


if __name__ == "__main__":
    app.run(debug=True, port=8000)



