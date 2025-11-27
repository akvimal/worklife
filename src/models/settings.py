"""Settings model for storing app settings in database."""

from peewee import Model, CharField, TextField
from src.models.database import db


class Setting(Model):
    """Key-value settings model."""

    key = CharField(max_length=100, unique=True)
    value = TextField()

    class Meta:
        database = db
        table_name = 'settings'

    @classmethod
    def get_setting(cls, key, default=None):
        """Get a setting value."""
        try:
            setting = cls.get(cls.key == key)
            return setting.value
        except cls.DoesNotExist:
            return default

    @classmethod
    def set_setting(cls, key, value):
        """Set a setting value."""
        setting, created = cls.get_or_create(key=key, defaults={'value': value})
        if not created:
            setting.value = value
            setting.save()
        return setting
