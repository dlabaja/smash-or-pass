from src.managers.database_manager import DatabaseManager


class StartManager:
    def start(self):
        DatabaseManager().start()
