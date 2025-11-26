import os

from flask import Flask, request

from managers.start_manager import StartManager
from src.controller.home_controller import HomeController
from src.controller.login_controller import LoginController
from src.controller.logout_controller import LogoutController
from src.controller.register_controller import RegisterController
from dotenv import load_dotenv

from src.ctx import ctx

load_dotenv()

app = Flask(__name__, template_folder="../templates", static_folder="../static")
app.secret_key = os.getenv("SECRET_KEY")


@app.route("/")
def home():
    return HomeController().process_request(request)


@app.route("/register", methods=["GET", "POST"])
def register():
    return RegisterController().process_request(request)


@app.route("/login", methods=["GET", "POST"])
def login():
    return LoginController().process_request(request)


@app.route("/logout")
def logout():
    return LogoutController().process_request(request)


@app.route("/new")
def new():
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
