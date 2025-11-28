from email_validator import validate_email
from flask import url_for
from werkzeug.utils import redirect

from src.controller.controller import Controller
from src.data.user import User
from src.enums.pages_enum import PagesEnum


class RegisterController(Controller):
    template_path = "register.html"

    def _process_POST(self, request, **kwargs):
        username = request.form.get("username").strip()
        password = request.form.get("password").strip()
        confirm_password = request.form.get("confirm_password").strip()
        email = request.form.get("email").strip()

        if password != confirm_password:
            return self.get_template(error_message="Passwords don't match")
        elif len(password) < 8:
            return self.get_template(error_message="Password is too short, you need at least 8 characters")
        try:
            if not validate_email(email, check_deliverability=True):
                return self.get_template(error_message="Invalid email")
        except:
            return self.get_template(error_message="Invalid email")

        user = User.register(username, password, email)
        if not user:
            return self.get_template(error_message="Invalid data")

        print(user)
        print(user.username)
        print(user.id)
        print(user.is_admin)
        User.add_to_session(user)

        return redirect(url_for(PagesEnum.HOME))
