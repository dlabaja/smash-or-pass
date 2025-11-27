from datetime import datetime

from sqlalchemy import func, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.managers.database_manager import Base
from src.models.post_model import PostModel
from src.models.user_model import UserModel


class InteractionModel(Base):
    __tablename__ = "interactions"

    id: Mapped[int] = mapped_column(primary_key=True)
    is_smashed: Mapped[bool]
    post_id: Mapped[int] = mapped_column(ForeignKey("posts.id"))
    post: Mapped["PostModel"] = relationship()
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    user: Mapped["UserModel"] = relationship()
    date: Mapped[datetime] = mapped_column(server_default=func.now())
