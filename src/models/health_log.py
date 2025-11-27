"""Health log model for tracking health activities."""

from datetime import datetime, timedelta
from peewee import Model, CharField, IntegerField, DateTimeField, FloatField
from src.models.database import db
from src.utils.constants import LOG_WATER, LOG_BREAK, LOG_POSTURE, LOG_EXERCISE


class HealthLog(Model):
    """Health activity log model."""

    log_type = CharField(max_length=50)  # water, break, posture, exercise
    value = FloatField(default=1.0)  # quantity or duration
    notes = CharField(max_length=255, null=True)
    timestamp = DateTimeField(default=datetime.now)

    class Meta:
        database = db
        table_name = 'health_logs'

    @classmethod
    def log_water(cls, glasses=1):
        """Log water intake."""
        return cls.create(log_type=LOG_WATER, value=glasses)

    @classmethod
    def log_break(cls, duration_minutes=5):
        """Log a break taken."""
        return cls.create(log_type=LOG_BREAK, value=duration_minutes)

    @classmethod
    def log_posture_check(cls):
        """Log a posture check."""
        return cls.create(log_type=LOG_POSTURE, value=1)

    @classmethod
    def log_exercise(cls, duration_minutes=5):
        """Log exercise/stretching."""
        return cls.create(log_type=LOG_EXERCISE, value=duration_minutes)

    @classmethod
    def get_today_logs(cls, log_type=None):
        """Get logs for today."""
        today_start = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
        query = cls.select().where(cls.timestamp >= today_start)

        if log_type:
            query = query.where(cls.log_type == log_type)

        return query.order_by(cls.timestamp.desc())

    @classmethod
    def get_logs_by_date(cls, date, log_type=None):
        """Get logs for a specific date."""
        start = datetime.combine(date, datetime.min.time())
        end = start + timedelta(days=1)

        query = cls.select().where(
            (cls.timestamp >= start) & (cls.timestamp < end)
        )

        if log_type:
            query = query.where(cls.log_type == log_type)

        return query.order_by(cls.timestamp.desc())

    @classmethod
    def get_weekly_summary(cls, log_type=None):
        """Get summary of logs for the past 7 days."""
        week_ago = datetime.now() - timedelta(days=7)
        query = cls.select().where(cls.timestamp >= week_ago)

        if log_type:
            query = query.where(cls.log_type == log_type)

        return query

    @classmethod
    def get_today_water_count(cls):
        """Get today's water intake count."""
        logs = cls.get_today_logs(LOG_WATER)
        return sum([log.value for log in logs])

    @classmethod
    def get_today_break_count(cls):
        """Get today's break count."""
        return cls.get_today_logs(LOG_BREAK).count()

    def to_dict(self):
        """Convert log to dictionary."""
        return {
            'id': self.id,
            'log_type': self.log_type,
            'value': self.value,
            'notes': self.notes,
            'timestamp': self.timestamp.isoformat(),
        }
