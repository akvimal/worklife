"""Health tracking widget."""

from datetime import datetime
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
                             QLabel, QProgressBar, QGroupBox, QGridLayout,
                             QListWidget, QListWidgetItem)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont
from src.models.health_log import HealthLog
from src.config import config
from src.utils.constants import LOG_WATER, LOG_BREAK, LOG_POSTURE, LOG_EXERCISE


class HealthWidget(QWidget):
    """Health tracking widget."""

    def __init__(self):
        super().__init__()
        self.init_ui()
        self.load_data()

        # Update data every minute
        self.update_timer = QTimer()
        self.update_timer.timeout.connect(self.load_data)
        self.update_timer.start(60000)

    def init_ui(self):
        """Initialize the UI."""
        layout = QVBoxLayout(self)

        # Header
        header = QLabel("Daily Health Tracking")
        header_font = QFont()
        header_font.setPointSize(14)
        header_font.setBold(True)
        header.setFont(header_font)
        layout.addWidget(header)

        # Goals section
        goals_layout = QGridLayout()

        # Water intake
        water_group = self.create_water_group()
        goals_layout.addWidget(water_group, 0, 0)

        # Breaks
        breaks_group = self.create_breaks_group()
        goals_layout.addWidget(breaks_group, 0, 1)

        # Posture checks
        posture_group = self.create_posture_group()
        goals_layout.addWidget(posture_group, 1, 0)

        # Exercise/Stretches
        exercise_group = self.create_exercise_group()
        goals_layout.addWidget(exercise_group, 1, 1)

        layout.addLayout(goals_layout)

        # Recent activity
        activity_label = QLabel("Today's Activity Log")
        activity_label.setStyleSheet("font-weight: bold; margin-top: 20px;")
        layout.addWidget(activity_label)

        self.activity_list = QListWidget()
        self.activity_list.setMaximumHeight(200)
        layout.addWidget(self.activity_list)

        layout.addStretch()

    def create_water_group(self):
        """Create water intake tracking group."""
        group = QGroupBox("Water Intake")
        layout = QVBoxLayout(group)

        self.water_label = QLabel("0 / 8 glasses")
        self.water_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.water_label)

        self.water_progress = QProgressBar()
        self.water_progress.setMaximum(100)
        layout.addWidget(self.water_progress)

        btn_layout = QHBoxLayout()
        add_water_btn = QPushButton("+ Glass")
        add_water_btn.clicked.connect(lambda: self.log_water(1))
        btn_layout.addWidget(add_water_btn)

        layout.addLayout(btn_layout)

        return group

    def create_breaks_group(self):
        """Create breaks tracking group."""
        group = QGroupBox("Breaks Taken")
        layout = QVBoxLayout(group)

        self.breaks_label = QLabel("0 / 8 breaks")
        self.breaks_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.breaks_label)

        self.breaks_progress = QProgressBar()
        self.breaks_progress.setMaximum(100)
        layout.addWidget(self.breaks_progress)

        btn_layout = QHBoxLayout()
        log_break_btn = QPushButton("Log Break")
        log_break_btn.clicked.connect(self.log_break)
        btn_layout.addWidget(log_break_btn)

        layout.addLayout(btn_layout)

        return group

    def create_posture_group(self):
        """Create posture check tracking group."""
        group = QGroupBox("Posture Checks")
        layout = QVBoxLayout(group)

        self.posture_label = QLabel("0 checks today")
        self.posture_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.posture_label)

        btn_layout = QHBoxLayout()
        check_posture_btn = QPushButton("Check Posture")
        check_posture_btn.clicked.connect(self.log_posture_check)
        btn_layout.addWidget(check_posture_btn)

        layout.addLayout(btn_layout)

        return group

    def create_exercise_group(self):
        """Create exercise/stretch tracking group."""
        group = QGroupBox("Stretches & Exercise")
        layout = QVBoxLayout(group)

        self.exercise_label = QLabel("0 minutes today")
        self.exercise_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.exercise_label)

        btn_layout = QHBoxLayout()
        log_exercise_btn = QPushButton("Log Exercise (5 min)")
        log_exercise_btn.clicked.connect(lambda: self.log_exercise(5))
        btn_layout.addWidget(log_exercise_btn)

        layout.addLayout(btn_layout)

        return group

    def log_water(self, glasses=1):
        """Log water intake."""
        HealthLog.log_water(glasses)
        self.load_data()

    def log_break(self):
        """Log a break."""
        HealthLog.log_break(5)
        self.load_data()

    def log_posture_check(self):
        """Log posture check."""
        HealthLog.log_posture_check()
        self.load_data()

    def log_exercise(self, minutes=5):
        """Log exercise."""
        HealthLog.log_exercise(minutes)
        self.load_data()

    def load_data(self):
        """Load and update health data."""
        # Water intake
        water_count = HealthLog.get_today_water_count()
        water_goal = config.get('daily_water_goal', 8)
        self.water_label.setText(f"{int(water_count)} / {water_goal} glasses")
        water_progress = min(100, int((water_count / water_goal) * 100))
        self.water_progress.setValue(water_progress)

        # Breaks
        break_count = HealthLog.get_today_break_count()
        break_goal = config.get('daily_break_goal', 8)
        self.breaks_label.setText(f"{break_count} / {break_goal} breaks")
        breaks_progress = min(100, int((break_count / break_goal) * 100))
        self.breaks_progress.setValue(breaks_progress)

        # Posture checks
        posture_logs = HealthLog.get_today_logs(LOG_POSTURE)
        posture_count = posture_logs.count()
        self.posture_label.setText(f"{posture_count} checks today")

        # Exercise
        exercise_logs = HealthLog.get_today_logs(LOG_EXERCISE)
        exercise_minutes = sum([log.value for log in exercise_logs])
        self.exercise_label.setText(f"{int(exercise_minutes)} minutes today")

        # Activity log
        self.load_activity_log()

    def load_activity_log(self):
        """Load recent activity log."""
        self.activity_list.clear()

        all_logs = HealthLog.get_today_logs().order_by(HealthLog.timestamp.desc()).limit(10)

        for log in all_logs:
            time_str = log.timestamp.strftime("%I:%M %p")

            if log.log_type == LOG_WATER:
                text = f"{time_str} - Drank {int(log.value)} glass(es) of water"
            elif log.log_type == LOG_BREAK:
                text = f"{time_str} - Took a {int(log.value)} minute break"
            elif log.log_type == LOG_POSTURE:
                text = f"{time_str} - Checked posture"
            elif log.log_type == LOG_EXERCISE:
                text = f"{time_str} - Exercised for {int(log.value)} minutes"
            else:
                text = f"{time_str} - {log.log_type}"

            item = QListWidgetItem(text)
            self.activity_list.addItem(item)
