"""Todo model for task management."""

from datetime import datetime
from peewee import Model, CharField, TextField, BooleanField, DateTimeField
from src.models.database import db
from src.utils.constants import PRIORITY_MEDIUM


class Todo(Model):
    """Todo item model."""

    title = CharField(max_length=255)
    description = TextField(null=True)
    priority = CharField(max_length=20, default=PRIORITY_MEDIUM)
    due_date = DateTimeField(null=True)
    completed = BooleanField(default=False)
    created_at = DateTimeField(default=datetime.now)
    completed_at = DateTimeField(null=True)

    class Meta:
        database = db
        table_name = 'todos'

    def mark_completed(self):
        """Mark todo as completed."""
        self.completed = True
        self.completed_at = datetime.now()
        self.save()

    def mark_incomplete(self):
        """Mark todo as incomplete."""
        self.completed = False
        self.completed_at = None
        self.save()

    @classmethod
    def get_active_todos(cls):
        """Get all active (not completed) todos."""
        return cls.select().where(cls.completed == False).order_by(cls.created_at.desc())

    @classmethod
    def get_completed_todos(cls):
        """Get all completed todos."""
        return cls.select().where(cls.completed == True).order_by(cls.completed_at.desc())

    @classmethod
    def get_today_todos(cls):
        """Get todos due today."""
        today = datetime.now().date()
        return cls.select().where(
            (cls.due_date.is_null(False)) &
            (cls.completed == False)
        ).order_by(cls.due_date)

    @classmethod
    def get_overdue_todos(cls):
        """Get overdue todos."""
        now = datetime.now()
        return cls.select().where(
            (cls.due_date < now) &
            (cls.completed == False)
        ).order_by(cls.due_date)

    def to_dict(self):
        """Convert todo to dictionary."""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'priority': self.priority,
            'due_date': self.due_date.isoformat() if self.due_date else None,
            'completed': self.completed,
            'created_at': self.created_at.isoformat(),
            'completed_at': self.completed_at.isoformat() if self.completed_at else None,
        }
