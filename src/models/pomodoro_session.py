"""Pomodoro session model for tracking focus sessions."""

from datetime import datetime, timedelta
from peewee import Model, DateTimeField, IntegerField, BooleanField, CharField
from src.models.database import db


class PomodoroSession(Model):
    """Pomodoro session tracking model."""

    session_type = CharField(max_length=20, default='work')  # work, short_break, long_break
    start_time = DateTimeField(default=datetime.now)
    end_time = DateTimeField(null=True)
    duration_minutes = IntegerField()
    completed = BooleanField(default=False)
    interrupted = BooleanField(default=False)

    class Meta:
        database = db
        table_name = 'pomodoro_sessions'

    def complete_session(self):
        """Mark session as completed."""
        self.completed = True
        self.end_time = datetime.now()
        self.save()

    def interrupt_session(self):
        """Mark session as interrupted."""
        self.interrupted = True
        self.end_time = datetime.now()
        self.save()

    @classmethod
    def create_session(cls, session_type, duration_minutes):
        """Create a new session."""
        return cls.create(
            session_type=session_type,
            duration_minutes=duration_minutes
        )

    @classmethod
    def get_today_sessions(cls):
        """Get all sessions for today."""
        today_start = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
        return cls.select().where(cls.start_time >= today_start).order_by(cls.start_time.desc())

    @classmethod
    def get_today_completed_count(cls):
        """Get count of completed work sessions today."""
        today_start = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
        return cls.select().where(
            (cls.start_time >= today_start) &
            (cls.session_type == 'work') &
            (cls.completed == True)
        ).count()

    @classmethod
    def get_today_focus_time(cls):
        """Get total focus time today in minutes."""
        sessions = cls.get_today_sessions()
        total = 0
        for session in sessions:
            if session.completed and session.session_type == 'work':
                total += session.duration_minutes
        return total

    @classmethod
    def get_weekly_sessions(cls):
        """Get sessions for the past 7 days."""
        week_ago = datetime.now() - timedelta(days=7)
        return cls.select().where(cls.start_time >= week_ago).order_by(cls.start_time.desc())

    def to_dict(self):
        """Convert session to dictionary."""
        return {
            'id': self.id,
            'session_type': self.session_type,
            'start_time': self.start_time.isoformat(),
            'end_time': self.end_time.isoformat() if self.end_time else None,
            'duration_minutes': self.duration_minutes,
            'completed': self.completed,
            'interrupted': self.interrupted,
        }
