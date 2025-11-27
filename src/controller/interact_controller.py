from flask import Request, redirect, url_for

from src.controller.controller import Controller
from src.data.post import Post
from src.enums.pages_enum import PagesEnum


class InteractController(Controller):
    def _process_POST(self, request: Request, **kwargs):
        smashed = request.form.get("is_smashed")
        id = request.form.get("post_id")
        if not smashed in ["true", "false"]:
            return "Invalid args", 400
        is_smashed = True if smashed == "true" else False
        Post.interact(id, is_smashed)
        return redirect(url_for(PagesEnum.POST, id=id))
