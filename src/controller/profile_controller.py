from flask import Request, abort

from src.controller.controller import Controller
from src.data.user import User


class ProfileController(Controller):
    template_path = "profile.html"

    def _process_GET(self, request: Request, **kwargs):
        user = User.get_by_username(kwargs.get("username"))
        if not user:
            return abort(404)

        smashed = User.get_smashed(user.id, 0)
        passed = User.get_passed(user.id, 0)
        return self.get_template(user=user,
                                 smashed=smashed,
                                 passed=passed)
