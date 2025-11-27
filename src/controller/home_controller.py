from flask import Request, session

from src.controller.controller import Controller


class HomeController(Controller):
    template_path = "index.html"
