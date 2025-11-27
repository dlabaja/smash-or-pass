from datetime import datetime

from sqlalchemy import ForeignKey, func
from sqlalchemy.orm import Mapped, relationship, mapped_column

from src.managers.database_manager import Base
from src.models.user_model import UserModel


class PostModel(Base):
    __tablename__ = "posts"

    id: Mapped[int] = mapped_column(primary_key=True)
    image_id: Mapped[str] = mapped_column(unique=True)
    description: Mapped[str] = mapped_column(default="")
    smashes: Mapped[int] = mapped_column(default=0)
    passes: Mapped[int] = mapped_column(default=0)
    author_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    author: Mapped["UserModel"] = relationship()
    uploaded: Mapped[datetime] = mapped_column(server_default=func.now())
