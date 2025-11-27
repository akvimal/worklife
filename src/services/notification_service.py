"""Notification service for displaying system notifications."""

from PyQt5.QtWidgets import QSystemTrayIcon
from plyer import notification
from src.config import config
from src.utils.constants import APP_NAME


class NotificationService:
    """Service for managing notifications."""

    def __init__(self, system_tray=None):
        self.system_tray = system_tray
        self.use_native = True  # Try to use native notifications when possible

    def show_notification(self, title, message, duration=5000, notification_type="info"):
        """
        Show a notification.

        Args:
            title: Notification title
            message: Notification message
            duration: Duration in milliseconds (default 5000)
            notification_type: Type of notification (info, warning, error)
        """
        if not config.get('notification_enabled', True):
            return

        # Try system tray notification first (works well on Windows)
        if self.system_tray:
            icon_type = {
                'info': QSystemTrayIcon.Information,
                'warning': QSystemTrayIcon.Warning,
                'error': QSystemTrayIcon.Critical
            }.get(notification_type, QSystemTrayIcon.Information)

            self.system_tray.showMessage(title, message, icon_type, duration)
        else:
            # Fallback to plyer notification
            try:
                notification.notify(
                    title=title,
                    message=message,
                    app_name=APP_NAME,
                    timeout=duration // 1000  # plyer uses seconds
                )
            except Exception as e:
                print(f"Error showing notification: {e}")

    def show_break_reminder(self):
        """Show break reminder notification."""
        from src.utils.constants import MSG_BREAK_TIME
        self.show_notification(
            "Break Time!",
            MSG_BREAK_TIME,
            duration=10000
        )

    def show_eye_break_reminder(self):
        """Show eye break reminder notification."""
        from src.utils.constants import MSG_EYE_BREAK
        self.show_notification(
            "Eye Break - 20-20-20 Rule",
            MSG_EYE_BREAK,
            duration=20000  # 20 seconds
        )

    def show_posture_check_reminder(self):
        """Show posture check reminder notification."""
        from src.utils.constants import MSG_POSTURE_CHECK
        self.show_notification(
            "Posture Check",
            MSG_POSTURE_CHECK,
            duration=7000
        )

    def show_water_reminder(self):
        """Show water reminder notification."""
        from src.utils.constants import MSG_WATER_REMINDER
        self.show_notification(
            "Hydration Time",
            MSG_WATER_REMINDER,
            duration=5000
        )

    def show_pomodoro_complete(self, session_type="work"):
        """Show Pomodoro session complete notification."""
        if session_type == "work":
            title = "Work Session Complete!"
            message = "Great focus! Time for a break."
        else:
            title = "Break Complete!"
            message = "Ready to get back to work?"

        self.show_notification(title, message, duration=7000)

    def show_custom_notification(self, title, message, duration=5000):
        """Show a custom notification."""
        self.show_notification(title, message, duration)
