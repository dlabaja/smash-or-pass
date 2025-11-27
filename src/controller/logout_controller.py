from flask import redirect, url_for

from src.controller.controller import Controller
from src.data.user import User
from src.enums.pages_enum import PagesEnum


class LogoutController(Controller):
    def _process_GET(self, request, **kwargs):
        User.pop_session()
        return redirect(url_for(PagesEnum.HOME))
