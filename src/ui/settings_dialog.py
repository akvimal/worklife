"""Settings dialog for configuring the application."""

from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QTabWidget,
                             QWidget, QLabel, QSpinBox, QCheckBox, QComboBox,
                             QPushButton, QGroupBox, QFormLayout, QMessageBox)
from PyQt5.QtCore import Qt
from src.config import config
from src.utils.constants import *


class SettingsDialog(QDialog):
    """Settings configuration dialog."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Settings")
        self.setMinimumSize(500, 600)
        self.setModal(True)

        self.init_ui()
        self.load_settings()

    def init_ui(self):
        """Initialize the user interface."""
        layout = QVBoxLayout(self)

        # Tab widget for different settings categories
        tabs = QTabWidget()
        layout.addWidget(tabs)

        # Create tabs
        tabs.addTab(self.create_timer_settings(), "Timer")
        tabs.addTab(self.create_reminder_settings(), "Reminders")
        tabs.addTab(self.create_notification_settings(), "Notifications")
        tabs.addTab(self.create_app_settings(), "Application")
        tabs.addTab(self.create_health_settings(), "Health Goals")

        # Buttons
        button_layout = QHBoxLayout()
        button_layout.addStretch()

        save_btn = QPushButton("Save")
        save_btn.clicked.connect(self.save_settings)
        button_layout.addWidget(save_btn)

        cancel_btn = QPushButton("Cancel")
        cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(cancel_btn)

        layout.addLayout(button_layout)

    def create_timer_settings(self):
        """Create timer settings tab."""
        widget = QWidget()
        layout = QVBoxLayout(widget)

        # Pomodoro Timer Settings
        pomodoro_group = QGroupBox("Pomodoro Timer")
        pomodoro_layout = QFormLayout()

        self.work_duration = QSpinBox()
        self.work_duration.setRange(1, 60)
        self.work_duration.setSuffix(" minutes")
        pomodoro_layout.addRow("Work Duration:", self.work_duration)

        self.short_break = QSpinBox()
        self.short_break.setRange(1, 30)
        self.short_break.setSuffix(" minutes")
        pomodoro_layout.addRow("Short Break:", self.short_break)

        self.long_break = QSpinBox()
        self.long_break.setRange(1, 60)
        self.long_break.setSuffix(" minutes")
        pomodoro_layout.addRow("Long Break:", self.long_break)

        self.auto_start_breaks = QCheckBox("Auto-start breaks")
        pomodoro_layout.addRow("", self.auto_start_breaks)

        self.auto_start_work = QCheckBox("Auto-start work sessions")
        pomodoro_layout.addRow("", self.auto_start_work)

        pomodoro_group.setLayout(pomodoro_layout)
        layout.addWidget(pomodoro_group)

        layout.addStretch()
        return widget

    def create_reminder_settings(self):
        """Create reminder settings tab."""
        widget = QWidget()
        layout = QVBoxLayout(widget)

        # Break Reminders
        break_group = QGroupBox("Break Reminders")
        break_layout = QFormLayout()

        self.break_reminder_enabled = QCheckBox("Enable break reminders")
        break_layout.addRow("", self.break_reminder_enabled)

        self.break_reminder_interval = QSpinBox()
        self.break_reminder_interval.setRange(5, 120)
        self.break_reminder_interval.setSuffix(" minutes")
        break_layout.addRow("Interval:", self.break_reminder_interval)

        break_group.setLayout(break_layout)
        layout.addWidget(break_group)

        # Eye Break (20-20-20 Rule)
        eye_group = QGroupBox("Eye Break (20-20-20 Rule)")
        eye_layout = QFormLayout()

        self.eye_break_enabled = QCheckBox("Enable eye break reminders")
        eye_layout.addRow("", self.eye_break_enabled)

        self.eye_break_interval = QSpinBox()
        self.eye_break_interval.setRange(5, 60)
        self.eye_break_interval.setSuffix(" minutes")
        eye_layout.addRow("Interval:", self.eye_break_interval)

        eye_group.setLayout(eye_layout)
        layout.addWidget(eye_group)

        # Posture Check
        posture_group = QGroupBox("Posture Check")
        posture_layout = QFormLayout()

        self.posture_check_enabled = QCheckBox("Enable posture check reminders")
        posture_layout.addRow("", self.posture_check_enabled)

        self.posture_check_interval = QSpinBox()
        self.posture_check_interval.setRange(15, 120)
        self.posture_check_interval.setSuffix(" minutes")
        posture_layout.addRow("Interval:", self.posture_check_interval)

        posture_group.setLayout(posture_layout)
        layout.addWidget(posture_group)

        # Water Reminder
        water_group = QGroupBox("Water Reminder")
        water_layout = QFormLayout()

        self.water_reminder_enabled = QCheckBox("Enable water reminders")
        water_layout.addRow("", self.water_reminder_enabled)

        self.water_reminder_interval = QSpinBox()
        self.water_reminder_interval.setRange(15, 180)
        self.water_reminder_interval.setSuffix(" minutes")
        water_layout.addRow("Interval:", self.water_reminder_interval)

        water_group.setLayout(water_layout)
        layout.addWidget(water_group)

        layout.addStretch()
        return widget

    def create_notification_settings(self):
        """Create notification settings tab."""
        widget = QWidget()
        layout = QVBoxLayout(widget)

        notification_group = QGroupBox("Notification Settings")
        notification_layout = QFormLayout()

        self.notification_enabled = QCheckBox("Enable notifications")
        notification_layout.addRow("", self.notification_enabled)

        self.sound_enabled = QCheckBox("Enable notification sounds")
        notification_layout.addRow("", self.sound_enabled)

        notification_group.setLayout(notification_layout)
        layout.addWidget(notification_group)

        layout.addStretch()
        return widget

    def create_app_settings(self):
        """Create application settings tab."""
        widget = QWidget()
        layout = QVBoxLayout(widget)

        app_group = QGroupBox("Application Settings")
        app_layout = QFormLayout()

        self.start_with_windows = QCheckBox("Start with Windows")
        app_layout.addRow("", self.start_with_windows)

        self.minimize_to_tray = QCheckBox("Minimize to system tray")
        app_layout.addRow("", self.minimize_to_tray)

        self.close_to_tray = QCheckBox("Close to system tray")
        app_layout.addRow("", self.close_to_tray)

        self.theme = QComboBox()
        self.theme.addItems(["Light", "Dark", "Auto"])
        app_layout.addRow("Theme:", self.theme)

        app_group.setLayout(app_layout)
        layout.addWidget(app_group)

        layout.addStretch()
        return widget

    def create_health_settings(self):
        """Create health goals settings tab."""
        widget = QWidget()
        layout = QVBoxLayout(widget)

        goals_group = QGroupBox("Daily Health Goals")
        goals_layout = QFormLayout()

        self.daily_water_goal = QSpinBox()
        self.daily_water_goal.setRange(1, 20)
        self.daily_water_goal.setSuffix(" glasses")
        goals_layout.addRow("Water intake goal:", self.daily_water_goal)

        self.daily_break_goal = QSpinBox()
        self.daily_break_goal.setRange(1, 20)
        self.daily_break_goal.setSuffix(" breaks")
        goals_layout.addRow("Break goal:", self.daily_break_goal)

        goals_group.setLayout(goals_layout)
        layout.addWidget(goals_group)

        layout.addStretch()
        return widget

    def load_settings(self):
        """Load current settings into UI."""
        # Timer settings
        self.work_duration.setValue(config.get('work_duration'))
        self.short_break.setValue(config.get('short_break'))
        self.long_break.setValue(config.get('long_break'))
        self.auto_start_breaks.setChecked(config.get('auto_start_breaks'))
        self.auto_start_work.setChecked(config.get('auto_start_work'))

        # Reminder settings
        self.break_reminder_enabled.setChecked(config.get('break_reminder_enabled'))
        self.break_reminder_interval.setValue(config.get('break_reminder_interval'))
        self.eye_break_enabled.setChecked(config.get('eye_break_enabled'))
        self.eye_break_interval.setValue(config.get('eye_break_interval'))
        self.posture_check_enabled.setChecked(config.get('posture_check_enabled'))
        self.posture_check_interval.setValue(config.get('posture_check_interval'))
        self.water_reminder_enabled.setChecked(config.get('water_reminder_enabled'))
        self.water_reminder_interval.setValue(config.get('water_reminder_interval'))

        # Notification settings
        self.notification_enabled.setChecked(config.get('notification_enabled'))
        self.sound_enabled.setChecked(config.get('sound_enabled'))

        # App settings
        self.start_with_windows.setChecked(config.get('start_with_windows'))
        self.minimize_to_tray.setChecked(config.get('minimize_to_tray'))
        self.close_to_tray.setChecked(config.get('close_to_tray'))

        theme = config.get('theme', 'light')
        theme_index = {'light': 0, 'dark': 1, 'auto': 2}.get(theme, 0)
        self.theme.setCurrentIndex(theme_index)

        # Health goals
        self.daily_water_goal.setValue(config.get('daily_water_goal'))
        self.daily_break_goal.setValue(config.get('daily_break_goal'))

    def save_settings(self):
        """Save settings and close dialog."""
        settings = {
            # Timer
            'work_duration': self.work_duration.value(),
            'short_break': self.short_break.value(),
            'long_break': self.long_break.value(),
            'auto_start_breaks': self.auto_start_breaks.isChecked(),
            'auto_start_work': self.auto_start_work.isChecked(),

            # Reminders
            'break_reminder_enabled': self.break_reminder_enabled.isChecked(),
            'break_reminder_interval': self.break_reminder_interval.value(),
            'eye_break_enabled': self.eye_break_enabled.isChecked(),
            'eye_break_interval': self.eye_break_interval.value(),
            'posture_check_enabled': self.posture_check_enabled.isChecked(),
            'posture_check_interval': self.posture_check_interval.value(),
            'water_reminder_enabled': self.water_reminder_enabled.isChecked(),
            'water_reminder_interval': self.water_reminder_interval.value(),

            # Notifications
            'notification_enabled': self.notification_enabled.isChecked(),
            'sound_enabled': self.sound_enabled.isChecked(),

            # App
            'start_with_windows': self.start_with_windows.isChecked(),
            'minimize_to_tray': self.minimize_to_tray.isChecked(),
            'close_to_tray': self.close_to_tray.isChecked(),
            'theme': ['light', 'dark', 'auto'][self.theme.currentIndex()],

            # Health goals
            'daily_water_goal': self.daily_water_goal.value(),
            'daily_break_goal': self.daily_break_goal.value(),
        }

        config.update(settings)

        QMessageBox.information(self, "Settings Saved", "Your settings have been saved successfully!")
        self.accept()
