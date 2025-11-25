from src.ctx import ctx
from src.models.user_model import UserModel
from src.utils.hash_utils import hash_str


class User:
    @staticmethod
    def register(username, password, email):
        user = UserModel(
            username=username,
            password=hash_str(password),
            email=email
        )
        return ctx.db.add(user)
