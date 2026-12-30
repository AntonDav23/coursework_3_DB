import os

from dotenv import load_dotenv

load_dotenv()


def get_db_config() -> dict:
    """Возвращает параметры подключения к PostgreSQL."""
    required = (
        "DB_NAME",
        "DB_USER",
        "DB_PASSWORD",
        "DB_HOST",
        "DB_PORT",
    )

    missing = [name for name in required if not os.getenv(name)]

    if missing:
        raise ValueError(f"Не заданы переменные окружения: {', '.join(missing)}")

    return {
        "dbname": os.getenv("DB_NAME"),
        "user": os.getenv("DB_USER"),
        "password": os.getenv("DB_PASSWORD"),
        "host": os.getenv("DB_HOST"),
        "port": int(os.getenv("DB_PORT")),
    }
