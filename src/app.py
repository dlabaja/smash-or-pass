from datetime import datetime
import os

from flask import Flask, request, render_template, session
from werkzeug.exceptions import RequestEntityTooLarge

from managers.start_manager import StartManager
from src.controller.interact_controller import InteractController
from src.controller.create_new_post_controller import CreateNewPostController
from src.controller.home_controller import HomeController
from src.controller.login_controller import LoginController
from src.controller.logout_controller import LogoutController
from src.controller.post_controller import PostController
from src.controller.profile_controller import ProfileController
from src.controller.register_controller import RegisterController
from dotenv import load_dotenv

from src.ctx import ctx
from src.data.user import User
from src.enums.sessions_enum import SessionsEnum

load_dotenv()

app = Flask(__name__, template_folder="../templates", static_folder="../static")
app.secret_key = os.getenv("SECRET_KEY")
app.config['MAX_CONTENT_LENGTH'] = 30 * 1000 * 1000


@app.context_processor
def global_jinja_vars():
    username = session.get(SessionsEnum.USERNAME)
    can_vote = User.is_logged()
    return dict(username=username, can_vote=can_vote)


@app.template_filter('format_datetime')
def format_datetime(value, fmt="%d.%m.%Y %H:%M"):
    if isinstance(value, str):
        value = datetime.fromisoformat(value)
    return value.strftime(fmt)


@app.errorhandler(RequestEntityTooLarge)
def handle_large_file(e):
    return "File too large", 413


@app.errorhandler(404)
def page_not_found(e):
    return render_template("not_found.html"), 404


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


@app.route("/new", methods=["GET", "POST"])
def new():
    return CreateNewPostController().process_request(request)


@app.route("/post/<id>")
def post(id):
    return PostController().process_request(request, id=id)


@app.route("/profile/<username>")
def profile(username):
    return ProfileController().process_request(request, username=username)


@app.route("/interact", methods=["POST"])
def interact():
    return InteractController().process_request(request)


if __name__ == "__main__":
    StartManager().start(ctx)
    app.run()
