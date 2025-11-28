from flask import session

from src.ctx import ctx
from src.enums.sessions_enum import SessionsEnum
from src.models.user_model import UserModel
from src.utils.hash_utils import hash_str, check_hash


class User:
    @staticmethod
    def register(username: str, password: str, email: str) -> UserModel | None:
        user = UserModel(
            username=username,
            password=hash_str(password),
            email=email
        )
        if ctx.db.add(user):
            return User.get_by_username(username)
        return None

    @staticmethod
    def login(username: str, password: str) -> UserModel | None:
        user = ctx.db.select_first(UserModel, UserModel.username == username)
        if not user:
            return None
        if not check_hash(user.password, password):
            return None
        return user

    @staticmethod
    def add_to_session(user: UserModel):
        session[SessionsEnum.USERNAME] = user.username
        session[SessionsEnum.USER_ID] = user.id
        session[SessionsEnum.IS_ADMIN] = user.is_admin

    @staticmethod
    def pop_session():
        try:
            session.pop(SessionsEnum.USERNAME)
            session.pop(SessionsEnum.USER_ID)
            session.pop(SessionsEnum.IS_ADMIN)
        except Exception as e:
            print(e)

    @staticmethod
    def get(id):
        return ctx.db.select_first(UserModel, UserModel.id == id)

    @staticmethod
    def get_by_username(username):
        return ctx.db.select_first(UserModel, UserModel.username == username)

    @staticmethod
    def is_logged():
        return session.get(SessionsEnum.USER_ID) is not None

    @staticmethod
    def get_id():
        return session.get(SessionsEnum.USER_ID)
