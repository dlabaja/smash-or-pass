from src.ctx import ctx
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
