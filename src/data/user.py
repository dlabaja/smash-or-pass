from src.ctx import ctx
from src.models.user_model import UserModel
from src.utils.hash_utils import hash_str, check_hash


class User:
    @staticmethod
    def register(username: str, password: str, email: str) -> bool:
        user = UserModel(
            username=username,
            password=hash_str(password),
            email=email
        )
        return ctx.db.add(user)

    @staticmethod
    def login(username: str, password: str) -> UserModel | None:
        user = ctx.db.select_first(UserModel, UserModel.username == username)
        if not user:
            return None
        if not check_hash(user.password, password):
            return None
        print(user.username)
        return user
