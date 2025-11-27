"""Main application window."""

from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QTabWidget, QLabel, QPushButton, QStatusBar, QMenuBar, QMenu, QAction)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QCloseEvent
from src.utils.constants import WINDOW_WIDTH, WINDOW_HEIGHT, MIN_WINDOW_WIDTH, MIN_WINDOW_HEIGHT, APP_NAME
from src.utils.helpers import get_greeting
from src.config import config


class MainWindow(QMainWindow):
    """Main application window."""

    def __init__(self):
        super().__init__()
        self.setWindowTitle(APP_NAME)
        self.setGeometry(100, 100, WINDOW_WIDTH, WINDOW_HEIGHT)
        self.setMinimumSize(MIN_WINDOW_WIDTH, MIN_WINDOW_HEIGHT)

        # Will be set by app
        self.services = {}

        # Initialize UI
        self.init_ui()
        self.create_menu_bar()

        # Timer for updating status
        self.update_timer = QTimer()
        self.update_timer.timeout.connect(self.update_status)
        self.update_timer.start(60000)  # Update every minute

    def init_ui(self):
        """Initialize the user interface."""
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Main layout
        layout = QVBoxLayout(central_widget)
        layout.setContentsMargins(10, 10, 10, 10)

        # Header
        header = self.create_header()
        layout.addWidget(header)

        # Tab widget for different sections
        self.tabs = QTabWidget()
        layout.addWidget(self.tabs)

        # Status bar
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.update_status()

        # Placeholder for tabs (will be populated later)
        self.create_placeholder_tabs()

    def create_header(self):
        """Create the header section."""
        header = QWidget()
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(0, 0, 0, 10)

        # Greeting label
        greeting_text = f"{get_greeting()}! Ready to be productive?"
        greeting_label = QLabel(greeting_text)
        greeting_label.setStyleSheet("font-size: 16px; font-weight: bold;")
        header_layout.addWidget(greeting_label)

        header_layout.addStretch()

        # Quick action buttons
        quick_break_btn = QPushButton("Quick Break")
        quick_break_btn.clicked.connect(self.on_quick_break)
        header_layout.addWidget(quick_break_btn)

        settings_btn = QPushButton("Settings")
        settings_btn.clicked.connect(self.open_settings)
        header_layout.addWidget(settings_btn)

        return header

    def create_placeholder_tabs(self):
        """Create tabs with actual widgets."""
        from src.ui.statistics_widget import StatisticsWidget
        from src.ui.todo_widget import TodoWidget
        from src.ui.health_widget import HealthWidget

        # Dashboard/Statistics tab
        self.stats_widget = StatisticsWidget()
        self.tabs.addTab(self.stats_widget, "Dashboard")

        # Todo tab
        self.todo_widget = TodoWidget()
        self.tabs.addTab(self.todo_widget, "Todo List")

        # Timer tab - will be set later when services are available
        self.timer_tab_index = self.tabs.count()
        timer_placeholder = QWidget()
        timer_layout = QVBoxLayout(timer_placeholder)
        timer_label = QLabel("Timer loading...")
        timer_label.setAlignment(Qt.AlignCenter)
        timer_layout.addWidget(timer_label)
        self.tabs.addTab(timer_placeholder, "Timer")

        # Health tab
        self.health_widget = HealthWidget()
        self.tabs.addTab(self.health_widget, "Health")

    def set_timer_widget(self, timer_widget):
        """Set the timer widget after services are initialized."""
        self.tabs.removeTab(self.timer_tab_index)
        self.tabs.insertTab(self.timer_tab_index, timer_widget, "Timer")
        self.timer_widget = timer_widget

    def create_menu_bar(self):
        """Create menu bar."""
        menubar = self.menuBar()

        # File menu
        file_menu = menubar.addMenu("File")

        settings_action = QAction("Settings", self)
        settings_action.triggered.connect(self.open_settings)
        file_menu.addAction(settings_action)

        file_menu.addSeparator()

        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

        # Help menu
        help_menu = menubar.addMenu("Help")

        about_action = QAction("About", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)

    def open_settings(self):
        """Open settings dialog."""
        from src.ui.settings_dialog import SettingsDialog
        dialog = SettingsDialog(self)
        if dialog.exec_():
            # Reload settings in services if needed
            if 'reminder_service' in self.services:
                self.services['reminder_service'].reload_settings()

    def show_about(self):
        """Show about dialog."""
        from PyQt5.QtWidgets import QMessageBox
        QMessageBox.about(
            self,
            "About Work Health Manager",
            f"<h2>{APP_NAME}</h2>"
            "<p>Version 1.0.0</p>"
            "<p>A desktop application to help manage work and maintain health.</p>"
            "<p>Features:</p>"
            "<ul>"
            "<li>Break reminders</li>"
            "<li>Pomodoro timer</li>"
            "<li>Todo list</li>"
            "<li>Health tracking</li>"
            "<li>Productivity statistics</li>"
            "</ul>"
        )

    def on_quick_break(self):
        """Handle quick break button click."""
        if 'notification_service' in self.services:
            self.services['notification_service'].show_break_reminder()
        self.status_bar.showMessage("Taking a quick break...", 5000)

    def update_status(self):
        """Update status bar."""
        from datetime import datetime
        current_time = datetime.now().strftime("%I:%M %p")
        self.status_bar.showMessage(f"Current time: {current_time}")

    def closeEvent(self, event: QCloseEvent):
        """Handle window close event."""
        if config.get('close_to_tray', True):
            # Hide window instead of closing
            event.ignore()
            self.hide()
            # System tray will show a message
        else:
            event.accept()
