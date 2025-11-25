from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, relationship, mapped_column

from src.managers.database_manager import Base
from src.models.user_model import UserModel


class PostModel(Base):
    __tablename__ = "posts"

    id: Mapped[int] = mapped_column(primary_key=True)
    link: Mapped[str]
    smashes: Mapped[int]
    passes: Mapped[int]
    author_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    author: Mapped["UserModel"] = relationship()
