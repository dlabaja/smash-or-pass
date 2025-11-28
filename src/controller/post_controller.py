from flask import Request, abort

from src.controller.controller import Controller
from src.data.post import Post
from src.data.user import User


class PostController(Controller):
    template_path = "post.html"

    def _process_GET(self, request: Request, **kwargs):
        post = Post.get(kwargs.get("id"))
        if not post:
            return abort(404)

        author = User.get(post.author_id)
        return self.get_template(post_id=post.image_id, author=author.username)
