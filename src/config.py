"""Configuration management for the application."""

import json
import os
from src.utils.helpers import get_app_data_dir
from src.utils.constants import *


class Config:
    """Application configuration manager."""

    def __init__(self):
        self.config_file = os.path.join(get_app_data_dir(), 'config.json')
        self.settings = self.load_settings()

    def load_settings(self):
        """Load settings from config file."""
        default_settings = {
            # Timer Settings
            'work_duration': DEFAULT_WORK_DURATION,
            'short_break': DEFAULT_SHORT_BREAK,
            'long_break': DEFAULT_LONG_BREAK,
            'auto_start_breaks': False,
            'auto_start_work': False,

            # Reminder Settings
            'break_reminder_enabled': True,
            'break_reminder_interval': DEFAULT_BREAK_REMINDER,
            'eye_break_enabled': True,
            'eye_break_interval': DEFAULT_EYE_BREAK,
            'posture_check_enabled': True,
            'posture_check_interval': DEFAULT_POSTURE_CHECK,
            'water_reminder_enabled': True,
            'water_reminder_interval': DEFAULT_WATER_REMINDER,

            # Notification Settings
            'sound_enabled': True,
            'notification_enabled': True,

            # App Settings
            'start_with_windows': False,
            'minimize_to_tray': True,
            'close_to_tray': True,
            'theme': 'light',  # light, dark, auto

            # Health Goals
            'daily_water_goal': 8,  # glasses
            'daily_break_goal': 8,  # breaks
        }

        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r') as f:
                    loaded_settings = json.load(f)
                    default_settings.update(loaded_settings)
            except Exception as e:
                print(f"Error loading config: {e}")

        return default_settings

    def save_settings(self):
        """Save settings to config file."""
        try:
            with open(self.config_file, 'w') as f:
                json.dump(self.settings, f, indent=4)
        except Exception as e:
            print(f"Error saving config: {e}")

    def get(self, key, default=None):
        """Get a setting value."""
        return self.settings.get(key, default)

    def set(self, key, value):
        """Set a setting value."""
        self.settings[key] = value
        self.save_settings()

    def update(self, settings_dict):
        """Update multiple settings at once."""
        self.settings.update(settings_dict)
        self.save_settings()


# Global config instance
config = Config()
