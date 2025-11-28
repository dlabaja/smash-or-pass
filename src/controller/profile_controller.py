from flask import Request, abort

from src.controller.controller import Controller
from src.data.user import User


class ProfileController(Controller):
    template_path = "profile.html"

    def _process_GET(self, request: Request, **kwargs):
        page_smashed = request.args.get("page_smashed", 0, type=int)
        page_passed = request.args.get("page_smashed", 0, type=int)
        user = User.get_by_username(kwargs.get("username"))
        if not user:
            return abort(404)

        smashed = User.get_smashed(user.id, page_smashed)
        passed = User.get_passed(user.id, page_passed)
        return self.get_template(user=user,
                                 smashed=smashed,
                                 passed=passed)
