from flask import Request, session

from src.controller.controller import Controller
from src.data.post import Post


class HomeController(Controller):
    template_path = "index.html"

    def _process_GET(self, request: Request, **kwargs):
        top_posts = Post.get_top(0)
        bottom_posts = Post.get_bottom(0)
        newest_posts = Post.get_newest(0)
        return self.get_template(top_posts=top_posts, bottom_posts=bottom_posts, newest_posts=newest_posts)
