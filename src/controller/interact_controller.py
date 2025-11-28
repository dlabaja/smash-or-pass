from flask import Request, redirect, url_for, session

from src.controller.controller import Controller
from src.data.post import Post
from src.data.user import User
from src.enums.pages_enum import PagesEnum


class InteractController(Controller):
    def _process_POST(self, request: Request, **kwargs):
        is_smashed = True if request.form.get("is_smashed") == "true" else False
        id = request.form.get("post_id")
        next_url = request.form.get("next") or url_for(PagesEnum.HOME)
        if Post.user_interacted_already(id, User.get_id()):
            return redirect(next_url)

        Post.interact(id, is_smashed)
        return redirect(next_url)
