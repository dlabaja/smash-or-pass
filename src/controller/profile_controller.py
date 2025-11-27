from flask import Request, session

from src.controller.controller import Controller
from src.enums.sessions_enum import SessionsEnum


class ProfileController(Controller):
    template_path = "profile.html"

    def _process_GET(self, request: Request, **kwargs):
        return self.get_template(username=session.get(SessionsEnum.USERNAME))
