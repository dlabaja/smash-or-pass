from typing import List

from flask import session

from src.ctx import ctx
from src.enums.sessions_enum import SessionsEnum
from src.models.interaction_model import InteractionModel
from src.models.post_model import PostModel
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

    @staticmethod
    def _get_profile_posts(user_id, is_smashed, page) -> List[PostModel]:
        results = ctx.db.select_all_join(
            PostModel,
            InteractionModel,
            (InteractionModel.post_id == PostModel.image_id) & (InteractionModel.user_id == PostModel.author_id),
            InteractionModel.user_id == user_id,
            InteractionModel.is_smashed == is_smashed,
            load_relations=[PostModel.author],
            order=InteractionModel.date.desc(),
            offset=page * 10,
            limit=10
        )
        return [post for post, interaction in results if post is not None]

    @staticmethod
    def get_smashed(user_id, page) -> List[PostModel]:
        return User._get_profile_posts(user_id, True, page)

    @staticmethod
    def get_passed(user_id, page) -> List[PostModel]:
        return User._get_profile_posts(user_id, False, page)
