"""Main application entry point."""

import sys
import os
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon
from src.models.database import init_database, close_database
from src.ui.main_window import MainWindow
from src.ui.system_tray import SystemTray
from src.ui.timer_widget import TimerWidget
from src.services.notification_service import NotificationService
from src.services.reminder_service import ReminderService
from src.services.timer_service import TimerService
from src.utils.constants import APP_NAME
from src.config import config


class WorkHealthApp(QApplication):
    """Main application class."""

    def __init__(self, argv):
        super().__init__(argv)
        self.setApplicationName(APP_NAME)
        self.setQuitOnLastWindowClosed(False)  # Keep app running when window closed

        # Enable high DPI scaling
        self.setAttribute(Qt.AA_EnableHighDpiScaling, True)
        self.setAttribute(Qt.AA_UseHighDpiPixmaps, True)

        # Initialize database
        init_database()

        # Create main window
        self.main_window = MainWindow()

        # Create system tray
        self.system_tray = SystemTray(self.main_window)
        self.system_tray.show()

        # Initialize services
        self.init_services()

        # Apply theme
        self.apply_theme()

        # Show main window
        self.main_window.show()

    def init_services(self):
        """Initialize application services."""
        # Notification service
        self.notification_service = NotificationService(self.system_tray)

        # Timer service
        self.timer_service = TimerService()

        # Reminder service
        self.reminder_service = ReminderService(self.notification_service)
        self.reminder_service.start()

        # Create timer widget and add to main window
        timer_widget = TimerWidget(self.timer_service, self.notification_service)
        self.main_window.set_timer_widget(timer_widget)

        # Store services in main window for access
        self.main_window.services = {
            'notification_service': self.notification_service,
            'timer_service': self.timer_service,
            'reminder_service': self.reminder_service,
        }

    def apply_theme(self):
        """Apply theme based on settings."""
        theme = config.get('theme', 'light')

        if theme == 'auto':
            # Try to detect system theme
            try:
                import darkdetect
                theme = 'dark' if darkdetect.isDark() else 'light'
            except:
                theme = 'light'

        # Load stylesheet
        style_path = os.path.join(os.path.dirname(__file__), '..', 'resources', 'styles', f'{theme}.qss')

        if os.path.exists(style_path):
            with open(style_path, 'r') as f:
                self.setStyleSheet(f.read())

    def cleanup(self):
        """Cleanup before exit."""
        # Save timer state
        if hasattr(self, 'timer_service'):
            self.timer_service.save_state()

        # Stop reminder service
        if hasattr(self, 'reminder_service'):
            self.reminder_service.stop()

        # Close database
        close_database()


def main():
    """Application entry point."""
    app = WorkHealthApp(sys.argv)

    # Cleanup on exit
    app.aboutToQuit.connect(app.cleanup)

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
