from src.managers.database_manager import DatabaseManager


class ContextManager:
    db = None

    def __init__(self):
        self.db = DatabaseManager()