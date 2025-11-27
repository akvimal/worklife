"""Database connection and initialization."""

from peewee import SqliteDatabase
from src.utils.helpers import get_db_path


# Initialize database
db = SqliteDatabase(get_db_path())


def init_database():
    """Initialize the database and create tables."""
    from src.models.todo import Todo
    from src.models.health_log import HealthLog
    from src.models.settings import Setting
    from src.models.pomodoro_session import PomodoroSession

    db.connect()
    db.create_tables([Todo, HealthLog, Setting, PomodoroSession], safe=True)
    print(f"Database initialized at: {get_db_path()}")


def close_database():
    """Close database connection."""
    if not db.is_closed():
        db.close()
