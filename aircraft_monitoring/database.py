import psycopg2

from aircraft_monitoring.config import get_db_config


class Database:
    """Класс для подключения к базе данных PostgreSQL."""

    def __init__(self):
        self.connection = None

    def connect(self):
        """Устанавливает соединение с базой данных."""
        if self.connection is None or self.connection.closed:
            self.connection = psycopg2.connect(**get_db_config())

        return self.connection

    def close(self):
        """Закрывает соединение с базой данных."""
        if self.connection is not None and not self.connection.closed:
            self.connection.close()
            self.connection = None
