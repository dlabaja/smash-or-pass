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
        select = self.select_all(model, *conditions, limit=1)
        if select:
            return select[0]
        return None

    def select_all(self, model: Type[T], *conditions, order=None, offset=None, limit=None) -> Optional[T]:
        stmt = select(model)
        for c in conditions:
            stmt = stmt.where(c)

        if order is not None:
            stmt = stmt.order_by(order)
        if offset is not None:
            stmt = stmt.offset(offset)
        if limit is not None:
            stmt = stmt.limit(limit)
        with Session(self.engine) as session:
            return session.execute(stmt).scalars().all()
