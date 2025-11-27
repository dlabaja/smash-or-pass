from flask import Request, session

from src.controller.controller import Controller


class HomeController(Controller):
    template_path = "index.html"

    def _process_GET(self, request: Request, **kwargs):
        return self.get_template(username=session.get("username"))
