from typing import Type, Optional, TypeVar, Tuple, List

from sqlalchemy import create_engine, select
from sqlalchemy.orm import DeclarativeBase, Session, selectinload


class Base(DeclarativeBase):
    pass


T = TypeVar("T")
U = TypeVar("U")


class DatabaseManager:

    def __init__(self):
        self.engine = None

    def start(self):
        self.engine = create_engine("sqlite:///database/database.db", echo=True)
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

    def select_all(self, model: Type[T], *conditions, order=None, offset=None, limit=None, load_relations=None) -> \
            Optional[T]:
        stmt = select(model)
        stmt = self._apply_select_args(stmt, *conditions, order=order, offset=offset, limit=limit,
                                       load_relations=load_relations)
        with Session(self.engine) as session:
            return session.execute(stmt).scalars().all()

    def select_all_join(self, model1: Type[T], model2: Type[U], join_condition, *conditions, order=None, offset=None,
                        limit=None, load_relations=None) -> List[Tuple[Optional[T], Optional[U]]]:
        stmt = select(model1, model2) \
            .outerjoin(
            model2,
            join_condition
        )
        stmt = self._apply_select_args(stmt, *conditions, order=order, offset=offset, limit=limit,
                                       load_relations=load_relations)
        with Session(self.engine) as session:
            rows = session.execute(stmt).all()
            return [(r[0], r[1]) for r in rows]

    def _apply_select_args(self, stmt, *conditions, order=None, offset=None, limit=None, load_relations=None):
        for c in conditions:
            stmt = stmt.where(c)
        if load_relations:
            for r in load_relations:
                stmt = stmt.options(selectinload(r))

        if order is not None:
            stmt = stmt.order_by(order)
        if offset is not None:
            stmt = stmt.offset(offset)
        if limit is not None:
            stmt = stmt.limit(limit)
        return stmt
