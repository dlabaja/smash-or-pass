from typing import Type, Optional, TypeVar

from sqlalchemy import create_engine, select
from sqlalchemy.orm import DeclarativeBase, Session


class Base(DeclarativeBase):
    pass


T = TypeVar("T")


class DatabaseManager:

    def __init__(self):
        self.engine = None

    def start(self):
        self.engine = create_engine("sqlite:///../database/database.db", echo=True)
        Base.metadata.create_all(self.engine)

    def add(self, object):
        return self.add_all([object])

    def add_all(self, objects):
        try:
            with Session(self.engine) as session:
                session.add_all(objects)
                session.commit()
                return True
        except Exception as e:
            print(e)
            return False

    # omg udělal jsem generiku v pythonu
    def select_first(self, model: Type[T], *conditions) -> Optional[T]:
        select = self.select_all(model, *conditions)
        if select:
            return select[0]
        return select

    def select_all(self, model: Type[T], *conditions) -> Optional[T]:
        stmt = select(model)
        for c in conditions:
            stmt = stmt.where(c)
        with Session(self.engine) as session:
            return session.execute(stmt).scalars().all()
