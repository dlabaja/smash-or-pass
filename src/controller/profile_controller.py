from flask import Request, abort

from src.controller.controller import Controller
from src.data.post import Post
from src.data.user import User


class ProfileController(Controller):
    template_path = "profile.html"

    def _process_GET(self, request: Request, **kwargs):
        page_user = request.args.get("page_user", 0, type=int)
        page_smashed = request.args.get("page_smashed", 0, type=int)
        page_passed = request.args.get("page_smashed", 0, type=int)
        user = User.get_by_username(kwargs.get("username"))
        if not user:
            return abort(404)

        user_posts = Post.get_user_posts(user.id, page_user)
        smashed = Post.get_smashed(user.id, page_smashed)
        passed = Post.get_passed(user.id, page_passed)
        print(user_posts, smashed, passed)
        return self.get_template(user=user,
                                 user_posts=user_posts,
                                 smashed=smashed,
                                 passed=passed)
