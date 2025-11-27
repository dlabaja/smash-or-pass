from flask import Request, session, redirect, url_for

from src.controller.controller import Controller
from src.data.user import User
from src.enums.pages_enum import PagesEnum
from src.enums.sessions_enum import SessionsEnum


class LoginController(Controller):
    template_path = "login.html"

    def _process_POST(self, request: Request):
        username = request.form.get("username").strip()
        password = request.form.get("password").strip()
        user = User.login(username, password)
        if not user:
            return self.get_template(error_message="User not found")

        session[SessionsEnum.USERNAME] = username
        session[SessionsEnum.USER_ID] = user.id
        session[SessionsEnum.IS_ADMIN] = user.is_admin
        return redirect(url_for(PagesEnum.HOME))
