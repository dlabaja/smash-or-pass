import secrets

from flask import url_for, make_response, session
from werkzeug.utils import redirect

from src.controller.controller import Controller
from src.enums.pages_enum import PagesEnum


class RegisterController(Controller):
    template_path = "register.html"

    def _process_POST(self, request):
        username = request.form.get("username")
        password = request.form.get("password")
        confirm_password = request.form.get("password")
        email = request.form.get("email")

        if password != confirm_password:
            return self.get_template(error_message="Passwords don't match")

        session["username"] = username

        return redirect(url_for(PagesEnum.HOME))
