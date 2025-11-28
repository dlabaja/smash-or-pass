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
    def get_feed(offset, order):
        return ctx.db.select_all(
            PostModel,
            order=order,
            offset=offset,
            limit=10
        )

    @staticmethod
    def get_top(offset):
        return Post.get_feed(offset, PostModel.smashes.desc())

    @staticmethod
    def get_bottom(offset):
        return Post.get_feed(offset, PostModel.passes.desc())

    @staticmethod
    def get_newest(offset):
        return Post.get_feed(offset, PostModel.uploaded.desc())
