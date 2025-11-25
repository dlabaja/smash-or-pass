import secrets

from email_validator import validate_email
from flask import url_for, make_response, session
from werkzeug.utils import redirect

from src.controller.controller import Controller
from src.data.user import User
from src.enums.pages_enum import PagesEnum
from src.enums.sessions_enum import SessionsEnum


class RegisterController(Controller):
    template_path = "register.html"

    def _process_POST(self, request):
        username = request.form.get("username")
        password = request.form.get("password")
        confirm_password = request.form.get("confirm_password")
        email = request.form.get("email")

        if password != confirm_password:
            return self.get_template(error_message="Passwords don't match")
        elif len(password) < 8:
            return self.get_template(error_message="Password is too short, you need at least 8 characters")
        try:
            if not validate_email(email, check_deliverability=True):
                return self.get_template(error_message="Invalid email")
        except:
            return self.get_template(error_message="Invalid email")

        if not User.register(username, password, email):
            return self.get_template(error_message="Invalid data")
        
        session[SessionsEnum.USERNAME] = username

        return redirect(url_for(PagesEnum.HOME))
