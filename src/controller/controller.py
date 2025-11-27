from flask import render_template, Request, url_for, redirect

from src.data.user import User
from src.enums.pages_enum import PagesEnum


class Controller:
    template_path = None
    requires_login = False

    def get_template(self, **params):
        return render_template(self.template_path, **params)

    def process_request(self, request: Request, **kwargs):
        match request.method:
            case "POST":
                return self._process_POST(request, **kwargs)
            case "GET":
                return self._process_GET(request, **kwargs)
        return None

    def _process_GET(self, request: Request, **kwargs):
        return redirect(url_for(PagesEnum.LOGIN)) \
            if self.requires_login and not User.is_logged() \
            else self.get_template()

    def _process_POST(self, request: Request, **kwargs):
        pass
