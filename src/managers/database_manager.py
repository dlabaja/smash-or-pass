from sqlalchemy import create_engine

class DatabaseManager:

    def __init__(self):
        self.engine = None

    def start(self):
        self.engine = create_engine("sqlite:///database.db", echo=True)

