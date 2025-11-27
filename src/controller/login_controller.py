from flask import Request, redirect, url_for

from src.controller.controller import Controller
from src.data.user import User
from src.enums.pages_enum import PagesEnum


class LoginController(Controller):
    template_path = "login.html"

    def _process_POST(self, request: Request, **kwargs):
        username = request.form.get("username").strip()
        password = request.form.get("password").strip()
        user = User.login(username, password)
        if not user:
            return self.get_template(error_message="User not found")

        User.add_to_session(user)
        return redirect(url_for(PagesEnum.HOME))
