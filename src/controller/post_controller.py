from flask import Request, session

from src.controller.controller import Controller
from src.data.post import Post
from src.data.user import User
from src.enums.sessions_enum import SessionsEnum


class PostController(Controller):
    template_path = "post.html"

    def _process_GET(self, request: Request, **kwargs):
        post = Post.get(kwargs.get("id"))
        if not post:
            return "Not found", 404
        print(session.get(SessionsEnum.USER_ID))

        cannot_vote = Post.user_interacted_already(post.id, session.get(SessionsEnum.USER_ID))
        author = User.get(post.author_id)

        return self.get_template(
            post_id=post.image_id,
            smashes=post.smashes,
            passes=post.passes,
            author=author.username,
            cannot_vote=cannot_vote
        )
