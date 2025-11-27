"""Pomodoro timer widget."""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
                             QLabel, QProgressBar)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from src.services.timer_service import TimerService


class TimerWidget(QWidget):
    """Pomodoro timer widget."""

    def __init__(self, timer_service, notification_service):
        super().__init__()
        self.timer_service = timer_service
        self.notification_service = notification_service

        self.init_ui()
        self.connect_signals()

    def init_ui(self):
        """Initialize the UI."""
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignCenter)

        # Header
        header = QLabel("Pomodoro Timer")
        header_font = QFont()
        header_font.setPointSize(16)
        header_font.setBold(True)
        header.setFont(header_font)
        header.setAlignment(Qt.AlignCenter)
        layout.addWidget(header)

        # Session type label
        self.session_label = QLabel("Ready to start")
        session_font = QFont()
        session_font.setPointSize(12)
        self.session_label.setFont(session_font)
        self.session_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.session_label)

        # Timer display
        self.timer_display = QLabel("25:00")
        timer_font = QFont()
        timer_font.setPointSize(48)
        timer_font.setBold(True)
        self.timer_display.setFont(timer_font)
        self.timer_display.setAlignment(Qt.AlignCenter)
        self.timer_display.setStyleSheet("color: #2c3e50; padding: 20px;")
        layout.addWidget(self.timer_display)

        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setMaximum(100)
        self.progress_bar.setValue(0)
        self.progress_bar.setTextVisible(False)
        self.progress_bar.setMaximumHeight(20)
        layout.addWidget(self.progress_bar)

        # Control buttons
        control_layout = QHBoxLayout()
        control_layout.setAlignment(Qt.AlignCenter)

        self.start_work_btn = QPushButton("Start Work")
        self.start_work_btn.setMinimumSize(120, 40)
        self.start_work_btn.clicked.connect(self.start_work)
        control_layout.addWidget(self.start_work_btn)

        self.pause_btn = QPushButton("Pause")
        self.pause_btn.setMinimumSize(120, 40)
        self.pause_btn.clicked.connect(self.toggle_pause)
        self.pause_btn.setEnabled(False)
        control_layout.addWidget(self.pause_btn)

        self.stop_btn = QPushButton("Stop")
        self.stop_btn.setMinimumSize(120, 40)
        self.stop_btn.clicked.connect(self.stop_timer)
        self.stop_btn.setEnabled(False)
        control_layout.addWidget(self.stop_btn)

        layout.addLayout(control_layout)

        # Break buttons
        break_layout = QHBoxLayout()
        break_layout.setAlignment(Qt.AlignCenter)

        self.short_break_btn = QPushButton("Short Break (5m)")
        self.short_break_btn.clicked.connect(self.start_short_break)
        break_layout.addWidget(self.short_break_btn)

        self.long_break_btn = QPushButton("Long Break (15m)")
        self.long_break_btn.clicked.connect(self.start_long_break)
        break_layout.addWidget(self.long_break_btn)

        layout.addLayout(break_layout)

        # Stats
        self.stats_label = QLabel("Sessions completed today: 0")
        self.stats_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.stats_label)

        self.update_stats()

    def connect_signals(self):
        """Connect timer service signals."""
        self.timer_service.tick.connect(self.on_tick)
        self.timer_service.session_started.connect(self.on_session_started)
        self.timer_service.session_completed.connect(self.on_session_completed)
        self.timer_service.session_interrupted.connect(self.on_session_interrupted)

    def start_work(self):
        """Start work session."""
        self.timer_service.start_work_session()
        self.start_work_btn.setEnabled(False)
        self.pause_btn.setEnabled(True)
        self.stop_btn.setEnabled(True)
        self.short_break_btn.setEnabled(False)
        self.long_break_btn.setEnabled(False)

    def start_short_break(self):
        """Start short break."""
        self.timer_service.start_short_break()
        self.start_work_btn.setEnabled(False)
        self.pause_btn.setEnabled(True)
        self.stop_btn.setEnabled(True)
        self.short_break_btn.setEnabled(False)
        self.long_break_btn.setEnabled(False)

    def start_long_break(self):
        """Start long break."""
        self.timer_service.start_long_break()
        self.start_work_btn.setEnabled(False)
        self.pause_btn.setEnabled(True)
        self.stop_btn.setEnabled(True)
        self.short_break_btn.setEnabled(False)
        self.long_break_btn.setEnabled(False)

    def toggle_pause(self):
        """Toggle pause/resume."""
        if self.timer_service.is_timer_running():
            self.timer_service.pause()
            self.pause_btn.setText("Resume")
        else:
            self.timer_service.resume()
            self.pause_btn.setText("Pause")

    def stop_timer(self):
        """Stop the timer."""
        self.timer_service.stop()

    def on_tick(self, remaining_seconds):
        """Update display on timer tick."""
        minutes = remaining_seconds // 60
        seconds = remaining_seconds % 60
        self.timer_display.setText(f"{minutes:02d}:{seconds:02d}")

        progress = self.timer_service.get_progress_percentage()
        self.progress_bar.setValue(progress)

    def on_session_started(self, session_type, duration):
        """Handle session start."""
        if session_type == 'work':
            self.session_label.setText("Work Session")
            self.timer_display.setStyleSheet("color: #e74c3c; padding: 20px;")
        elif session_type == 'short_break':
            self.session_label.setText("Short Break")
            self.timer_display.setStyleSheet("color: #27ae60; padding: 20px;")
        elif session_type == 'long_break':
            self.session_label.setText("Long Break")
            self.timer_display.setStyleSheet("color: #3498db; padding: 20px;")

    def on_session_completed(self, session_type):
        """Handle session completion."""
        self.notification_service.show_pomodoro_complete(session_type)
        self.reset_ui()
        self.update_stats()

    def on_session_interrupted(self):
        """Handle session interruption."""
        self.reset_ui()

    def reset_ui(self):
        """Reset UI to initial state."""
        self.session_label.setText("Ready to start")
        self.timer_display.setText("25:00")
        self.timer_display.setStyleSheet("color: #2c3e50; padding: 20px;")
        self.progress_bar.setValue(0)

        self.start_work_btn.setEnabled(True)
        self.pause_btn.setEnabled(False)
        self.pause_btn.setText("Pause")
        self.stop_btn.setEnabled(False)
        self.short_break_btn.setEnabled(True)
        self.long_break_btn.setEnabled(True)

    def update_stats(self):
        """Update session statistics."""
        count = self.timer_service.get_sessions_completed_today()
        self.stats_label.setText(f"Sessions completed today: {count}")
