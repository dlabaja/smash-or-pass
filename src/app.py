from flask import Flask, render_template

from managers.start_manager import StartManager
from src.managers.context_manager import ContextManager

app = Flask(__name__, template_folder="../templates")
ctx = ContextManager()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/register")
def register():
    return "Register"


@app.route("/login")
def login():
    return "Login"


@app.route("/create")
def create():
    return "Create new post"


@app.route("/post")
def post():
    return "Post with id"


@app.route("/profile")
def profile():
    return "Profile of..."


if __name__ == "__main__":
    StartManager().start(ctx)
    app.run()
