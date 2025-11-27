from flask import Request, redirect, url_for, session

from src.controller.controller import Controller
from src.data.post import Post
from src.enums.pages_enum import PagesEnum
from src.enums.sessions_enum import SessionsEnum


class InteractController(Controller):
    def _process_POST(self, request: Request, **kwargs):
        is_smashed = request.form.get("is_smashed")
        id = request.form.get("post_id")
        if Post.user_interacted_already(id, session.get(SessionsEnum.USER_ID)):
            return redirect(url_for(PagesEnum.POST, id=id))

        Post.interact(id, is_smashed)
        return redirect(url_for(PagesEnum.POST, id=id))
