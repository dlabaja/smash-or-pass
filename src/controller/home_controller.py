from flask import Request

from src.controller.controller import Controller
from src.data.post import Post
from src.data.user import User


class HomeController(Controller):
    template_path = "index.html"

    def _process_GET(self, request: Request, **kwargs):
        page_top = request.args.get("page_top", 0, type=int)
        page_bottom = request.args.get("page_bottom", 0, type=int)
        page_newest = request.args.get("page_newest", 0, type=int)
        top_posts = Post.get_top(page_top)
        bottom_posts = Post.get_bottom(page_bottom)
        newest_posts = Post.get_newest(page_newest)
        return self.get_template(top_posts=top_posts, bottom_posts=bottom_posts, newest_posts=newest_posts)
