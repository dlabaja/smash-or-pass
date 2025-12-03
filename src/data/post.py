from typing import List

from src.ctx import ctx
from src.data.user import User
from src.models.interaction_model import InteractionModel
from src.models.post_model import PostModel


class Post:
    @staticmethod
    def create(id: str, description: str, author_id: int) -> bool:
        post = PostModel(
            image_id=id,
            description=description,
            author_id=author_id
        )
        return ctx.db.add(post)

    @staticmethod
    def interact(id, is_smashed):
        post = Post.get(id)
        if not post:
            return False

        if is_smashed:
            post.smashes += 1
        else:
            post.passes += 1

        interaction = InteractionModel(
            is_smashed=is_smashed,
            post_id=id,
            user_id=User.get_id()
        )

        return ctx.db.add_all([post, interaction])

    @staticmethod
    def get(id):
        return ctx.db.select_first(PostModel, PostModel.image_id == id)

    @staticmethod
    def user_interacted_already(id, user_id) -> bool:
        return ctx.db.select_first(InteractionModel,
                                   InteractionModel.post_id == id,
                                   InteractionModel.user_id == user_id) is not None

    @staticmethod
    def get_feed(page, order) -> List[PostModel]:
        user_id = User.get_id()
        limit = 10

        if user_id:
            results = ctx.db.select_all_join(
                PostModel,
                InteractionModel,
                (InteractionModel.post_id == PostModel.image_id) & (InteractionModel.user_id == user_id),
                InteractionModel.id.is_(None),
                PostModel.author_id.is_not(user_id),
                load_relations=[PostModel.author],
                order=order,
                offset=page * limit,
                limit=limit
            )
            return [post for post, interaction in results if post is not None]
        return ctx.db.select_all(
            PostModel,
            load_relations=[PostModel.author],
            order=order,
            offset=page * limit,
            limit=10
        )

    @staticmethod
    def get_top(page):
        return Post.get_feed(page, PostModel.smashes.desc())

    @staticmethod
    def get_bottom(page):
        return Post.get_feed(page, PostModel.passes.desc())

    @staticmethod
    def get_newest(page):
        return Post.get_feed(page, PostModel.uploaded.desc())

    @staticmethod
    def _get_profile_posts(user_id, is_smashed, page) -> List[PostModel]:
        results = ctx.db.select_all_join(
            PostModel,
            InteractionModel,
            (InteractionModel.post_id == PostModel.image_id) & (InteractionModel.user_id == user_id),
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
        return Post._get_profile_posts(user_id, True, page)

    @staticmethod
    def get_passed(user_id, page) -> List[PostModel]:
        return Post._get_profile_posts(user_id, False, page)

    @staticmethod
    def get_user_posts(user_id, page) -> List[PostModel]:
        return ctx.db.select_all(
            PostModel,
            PostModel.author_id == user_id,
            load_relations=[PostModel.author],
            order=PostModel.uploaded.desc(),
            offset=page * 10,
            limit=10
        )

    @staticmethod
    def can_vote(image_id):
        return User.is_logged() and not Post.user_interacted_already(image_id, User.get_id())
