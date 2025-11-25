from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session


class Base(DeclarativeBase):
    pass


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
        except:
            print("Add failed")
            return False
