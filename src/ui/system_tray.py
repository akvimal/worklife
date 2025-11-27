"""System tray integration."""

from PyQt5.QtWidgets import QSystemTrayIcon, QMenu, QAction
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import QCoreApplication
from src.utils.constants import APP_NAME


class SystemTray(QSystemTrayIcon):
    """System tray icon and menu."""

    def __init__(self, main_window):
        # For now, use a default icon (we'll add a proper icon later)
        icon = self.get_default_icon()
        super().__init__(icon, parent=main_window)

        self.main_window = main_window
        self.setToolTip(APP_NAME)

        # Create context menu
        self.create_menu()

        # Connect signals
        self.activated.connect(self.on_tray_activated)

    def get_default_icon(self):
        """Get default icon (creates a simple icon if none exists)."""
        # TODO: Load actual icon from resources
        # For now, we'll use the application style's standard icon
        from PyQt5.QtWidgets import QApplication
        style = QApplication.style()
        return style.standardIcon(style.SP_ComputerIcon)

    def create_menu(self):
        """Create the context menu."""
        menu = QMenu()

        # Show/Hide window
        show_action = QAction("Show Window", self)
        show_action.triggered.connect(self.show_window)
        menu.addAction(show_action)

        menu.addSeparator()

        # Quick actions
        quick_break_action = QAction("Take Quick Break", self)
        quick_break_action.triggered.connect(self.on_quick_break)
        menu.addAction(quick_break_action)

        start_timer_action = QAction("Start Pomodoro", self)
        start_timer_action.triggered.connect(self.on_start_timer)
        menu.addAction(start_timer_action)

        menu.addSeparator()

        # Settings
        settings_action = QAction("Settings", self)
        settings_action.triggered.connect(self.on_settings)
        menu.addAction(settings_action)

        menu.addSeparator()

        # Quit
        quit_action = QAction("Quit", self)
        quit_action.triggered.connect(self.on_quit)
        menu.addAction(quit_action)

        self.setContextMenu(menu)

    def on_tray_activated(self, reason):
        """Handle tray icon activation."""
        if reason == QSystemTrayIcon.Trigger:  # Left click
            self.toggle_window()
        elif reason == QSystemTrayIcon.DoubleClick:  # Double click
            self.show_window()

    def show_window(self):
        """Show and activate main window."""
        self.main_window.show()
        self.main_window.activateWindow()
        self.main_window.raise_()

    def toggle_window(self):
        """Toggle window visibility."""
        if self.main_window.isVisible():
            self.main_window.hide()
        else:
            self.show_window()

    def on_quick_break(self):
        """Handle quick break action."""
        # TODO: Implement quick break
        self.showMessage(
            "Break Time",
            "Time for a quick break! Stand up and stretch.",
            QSystemTrayIcon.Information,
            5000
        )

    def on_start_timer(self):
        """Handle start timer action."""
        # TODO: Implement start timer
        self.showMessage(
            "Pomodoro Timer",
            "Pomodoro timer started!",
            QSystemTrayIcon.Information,
            3000
        )
        self.show_window()

    def on_settings(self):
        """Handle settings action."""
        # TODO: Open settings dialog
        self.show_window()
        # Switch to settings or open settings dialog

    def on_quit(self):
        """Handle quit action."""
        self.main_window.close()
        QCoreApplication.quit()

    def show_notification(self, title, message, duration=5000):
        """Show a system notification."""
        self.showMessage(title, message, QSystemTrayIcon.Information, duration)
