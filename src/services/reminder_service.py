"""Reminder service for scheduling periodic reminders."""

import schedule
import time
from PyQt5.QtCore import QThread, pyqtSignal
from src.config import config
from src.models.health_log import HealthLog
from src.utils.constants import LOG_BREAK


class ReminderWorker(QThread):
    """Background worker for running scheduled tasks."""

    # Signals
    break_reminder = pyqtSignal()
    eye_break_reminder = pyqtSignal()
    posture_check_reminder = pyqtSignal()
    water_reminder = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.running = True
        self.scheduler = schedule.Scheduler()
        self.setup_reminders()

    def setup_reminders(self):
        """Setup all reminder schedules."""
        self.scheduler.clear()

        # Break reminder
        if config.get('break_reminder_enabled', True):
            interval = config.get('break_reminder_interval', 30)
            self.scheduler.every(interval).minutes.do(self.trigger_break_reminder)

        # Eye break reminder
        if config.get('eye_break_enabled', True):
            interval = config.get('eye_break_interval', 20)
            self.scheduler.every(interval).minutes.do(self.trigger_eye_break_reminder)

        # Posture check reminder
        if config.get('posture_check_enabled', True):
            interval = config.get('posture_check_interval', 45)
            self.scheduler.every(interval).minutes.do(self.trigger_posture_check_reminder)

        # Water reminder
        if config.get('water_reminder_enabled', True):
            interval = config.get('water_reminder_interval', 60)
            self.scheduler.every(interval).minutes.do(self.trigger_water_reminder)

    def trigger_break_reminder(self):
        """Trigger break reminder."""
        self.break_reminder.emit()
        # Log the reminder
        HealthLog.log_break(5)

    def trigger_eye_break_reminder(self):
        """Trigger eye break reminder."""
        self.eye_break_reminder.emit()

    def trigger_posture_check_reminder(self):
        """Trigger posture check reminder."""
        self.posture_check_reminder.emit()

    def trigger_water_reminder(self):
        """Trigger water reminder."""
        self.water_reminder.emit()

    def run(self):
        """Run the scheduler loop."""
        while self.running:
            self.scheduler.run_pending()
            time.sleep(1)

    def stop(self):
        """Stop the worker."""
        self.running = False
        self.wait()

    def reload_settings(self):
        """Reload reminder settings."""
        self.setup_reminders()


class ReminderService:
    """Service for managing reminders."""

    def __init__(self, notification_service):
        self.notification_service = notification_service
        self.worker = ReminderWorker()

        # Connect signals
        self.worker.break_reminder.connect(self.on_break_reminder)
        self.worker.eye_break_reminder.connect(self.on_eye_break_reminder)
        self.worker.posture_check_reminder.connect(self.on_posture_check_reminder)
        self.worker.water_reminder.connect(self.on_water_reminder)

    def start(self):
        """Start the reminder service."""
        self.worker.start()

    def stop(self):
        """Stop the reminder service."""
        self.worker.stop()

    def reload_settings(self):
        """Reload reminder settings from config."""
        self.worker.reload_settings()

    def on_break_reminder(self):
        """Handle break reminder."""
        self.notification_service.show_break_reminder()

    def on_eye_break_reminder(self):
        """Handle eye break reminder."""
        self.notification_service.show_eye_break_reminder()

    def on_posture_check_reminder(self):
        """Handle posture check reminder."""
        self.notification_service.show_posture_check_reminder()

    def on_water_reminder(self):
        """Handle water reminder."""
        self.notification_service.show_water_reminder()

    def trigger_manual_break(self):
        """Manually trigger a break reminder."""
        self.on_break_reminder()

    def snooze_all(self, minutes=10):
        """Snooze all reminders for a specified time."""
        # TODO: Implement snooze functionality
        pass
