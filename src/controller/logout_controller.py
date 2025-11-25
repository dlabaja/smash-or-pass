from flask import session, redirect, url_for

from src.controller.controller import Controller
from src.enums.pages_enum import PagesEnum
from src.enums.sessions_enum import SessionsEnum


class LogoutController(Controller):
    def _process_GET(self, request):
        session.pop(SessionsEnum.USERNAME)
        return redirect(url_for(PagesEnum.HOME))
