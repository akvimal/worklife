"""Utility helper functions."""

import os
from datetime import datetime, timedelta
from pathlib import Path


def get_app_data_dir():
    """Get the application data directory."""
    if os.name == 'nt':  # Windows
        app_data = os.getenv('APPDATA')
        app_dir = os.path.join(app_data, 'WorkHealthManager')
    else:
        home = Path.home()
        app_dir = os.path.join(home, '.workhealthmanager')

    # Create directory if it doesn't exist
    os.makedirs(app_dir, exist_ok=True)
    return app_dir


def get_db_path():
    """Get the database file path."""
    from src.utils.constants import DB_NAME
    return os.path.join(get_app_data_dir(), DB_NAME)


def format_duration(seconds):
    """Format seconds into readable duration string."""
    if seconds < 60:
        return f"{seconds}s"
    elif seconds < 3600:
        minutes = seconds // 60
        return f"{minutes}m"
    else:
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        return f"{hours}h {minutes}m"


def format_time_remaining(seconds):
    """Format remaining time for timer display."""
    minutes = seconds // 60
    secs = seconds % 60
    return f"{minutes:02d}:{secs:02d}"


def is_today(date_obj):
    """Check if a date is today."""
    if isinstance(date_obj, str):
        date_obj = datetime.fromisoformat(date_obj)
    return date_obj.date() == datetime.now().date()


def is_this_week(date_obj):
    """Check if a date is in the current week."""
    if isinstance(date_obj, str):
        date_obj = datetime.fromisoformat(date_obj)

    today = datetime.now().date()
    week_start = today - timedelta(days=today.weekday())
    week_end = week_start + timedelta(days=6)

    return week_start <= date_obj.date() <= week_end


def get_greeting():
    """Get time-appropriate greeting."""
    hour = datetime.now().hour
    if hour < 12:
        return "Good morning"
    elif hour < 17:
        return "Good afternoon"
    else:
        return "Good evening"
