"""Statistics and dashboard widget."""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                             QGroupBox, QGridLayout, QProgressBar, QTableWidget,
                             QTableWidgetItem, QPushButton)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont
from src.services.statistics_service import StatisticsService
from src.utils.helpers import format_duration


class StatisticsWidget(QWidget):
    """Statistics and dashboard widget."""

    def __init__(self):
        super().__init__()
        self.stats_service = StatisticsService()
        self.init_ui()
        self.load_data()

        # Auto-refresh every 5 minutes
        self.refresh_timer = QTimer()
        self.refresh_timer.timeout.connect(self.load_data)
        self.refresh_timer.start(300000)  # 5 minutes

    def init_ui(self):
        """Initialize the UI."""
        layout = QVBoxLayout(self)

        # Header
        header_layout = QHBoxLayout()

        header = QLabel("Productivity Dashboard")
        header_font = QFont()
        header_font.setPointSize(14)
        header_font.setBold(True)
        header.setFont(header_font)
        header_layout.addWidget(header)

        header_layout.addStretch()

        refresh_btn = QPushButton("Refresh")
        refresh_btn.clicked.connect(self.load_data)
        header_layout.addWidget(refresh_btn)

        layout.addLayout(header_layout)

        # Productivity score
        self.score_label = QLabel("Today's Productivity Score: 0/100")
        score_font = QFont()
        score_font.setPointSize(12)
        self.score_label.setFont(score_font)
        layout.addWidget(self.score_label)

        self.score_progress = QProgressBar()
        self.score_progress.setMaximum(100)
        self.score_progress.setMinimumHeight(30)
        layout.addWidget(self.score_progress)

        # Today's summary
        today_group = QGroupBox("Today's Summary")
        today_layout = QGridLayout()

        # Create metric cards
        self.todos_label = self.create_metric_label("Todos", "0/0")
        today_layout.addWidget(self.todos_label, 0, 0)

        self.focus_label = self.create_metric_label("Focus Time", "0m")
        today_layout.addWidget(self.focus_label, 0, 1)

        self.sessions_label = self.create_metric_label("Sessions", "0")
        today_layout.addWidget(self.sessions_label, 1, 0)

        self.water_label = self.create_metric_label("Water", "0/8")
        today_layout.addWidget(self.water_label, 1, 1)

        self.breaks_label = self.create_metric_label("Breaks", "0/8")
        today_layout.addWidget(self.breaks_label, 2, 0)

        today_group.setLayout(today_layout)
        layout.addWidget(today_group)

        # Weekly summary
        week_group = QGroupBox("This Week's Summary")
        week_layout = QGridLayout()

        self.week_focus_label = self.create_metric_label("Total Focus", "0m")
        week_layout.addWidget(self.week_focus_label, 0, 0)

        self.week_sessions_label = self.create_metric_label("Total Sessions", "0")
        week_layout.addWidget(self.week_sessions_label, 0, 1)

        self.week_todos_label = self.create_metric_label("Completed Todos", "0")
        week_layout.addWidget(self.week_todos_label, 1, 0)

        self.week_avg_label = self.create_metric_label("Avg Daily Focus", "0m")
        week_layout.addWidget(self.week_avg_label, 1, 1)

        week_group.setLayout(week_layout)
        layout.addWidget(week_group)

        # Daily breakdown table
        breakdown_label = QLabel("Last 7 Days Breakdown")
        breakdown_label.setStyleSheet("font-weight: bold; margin-top: 10px;")
        layout.addWidget(breakdown_label)

        self.breakdown_table = QTableWidget()
        self.breakdown_table.setColumnCount(5)
        self.breakdown_table.setHorizontalHeaderLabels(["Date", "Focus Time", "Sessions", "Water", "Breaks"])
        self.breakdown_table.horizontalHeader().setStretchLastSection(True)
        self.breakdown_table.setEditTriggers(QTableWidget.NoEditTriggers)
        layout.addWidget(self.breakdown_table)

        layout.addStretch()

    def create_metric_label(self, title, value):
        """Create a metric display label."""
        widget = QWidget()
        widget_layout = QVBoxLayout(widget)
        widget_layout.setAlignment(Qt.AlignCenter)

        title_label = QLabel(title)
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("color: #7f8c8d; font-size: 11px;")
        widget_layout.addWidget(title_label)

        value_label = QLabel(value)
        value_label.setAlignment(Qt.AlignCenter)
        value_font = QFont()
        value_font.setPointSize(16)
        value_font.setBold(True)
        value_label.setFont(value_font)
        value_label.setStyleSheet("color: #2c3e50;")
        widget_layout.addWidget(value_label)

        # Store reference to value label for updates
        widget.value_label = value_label

        return widget

    def load_data(self):
        """Load and display statistics."""
        # Today's summary
        today = self.stats_service.get_today_summary()

        self.todos_label.value_label.setText(
            f"{today['todos_completed']}/{today['todos_total']}"
        )

        self.focus_label.value_label.setText(
            f"{today['focus_time_minutes']}m"
        )

        self.sessions_label.value_label.setText(
            f"{today['sessions_completed']}"
        )

        self.water_label.value_label.setText(
            f"{today['water_count']}/{today['water_goal']}"
        )

        self.breaks_label.value_label.setText(
            f"{today['break_count']}/{today['break_goal']}"
        )

        # Productivity score
        score = self.stats_service.get_productivity_score()
        self.score_label.setText(f"Today's Productivity Score: {score}/100")
        self.score_progress.setValue(score)

        # Set color based on score
        if score >= 80:
            color = "#27ae60"  # Green
        elif score >= 60:
            color = "#f39c12"  # Orange
        else:
            color = "#e74c3c"  # Red

        self.score_progress.setStyleSheet(f"""
            QProgressBar {{
                border: 2px solid grey;
                border-radius: 5px;
                text-align: center;
            }}
            QProgressBar::chunk {{
                background-color: {color};
            }}
        """)

        # Weekly summary
        weekly = self.stats_service.get_weekly_summary()

        self.week_focus_label.value_label.setText(
            f"{weekly['total_focus_minutes']}m"
        )

        self.week_sessions_label.value_label.setText(
            f"{weekly['total_sessions']}"
        )

        self.week_todos_label.value_label.setText(
            f"{weekly['completed_todos']}"
        )

        self.week_avg_label.value_label.setText(
            f"{weekly['avg_daily_focus']}m"
        )

        # Daily breakdown
        self.load_breakdown_table()

    def load_breakdown_table(self):
        """Load daily breakdown table."""
        breakdown = self.stats_service.get_daily_breakdown(7)

        self.breakdown_table.setRowCount(len(breakdown))

        for i, day in enumerate(breakdown):
            # Date
            date_item = QTableWidgetItem(f"{day['day_name']} {day['date']}")
            self.breakdown_table.setItem(i, 0, date_item)

            # Focus time
            focus_item = QTableWidgetItem(f"{day['focus_minutes']} min")
            focus_item.setTextAlignment(Qt.AlignCenter)
            self.breakdown_table.setItem(i, 1, focus_item)

            # Sessions
            sessions_item = QTableWidgetItem(str(day['sessions']))
            sessions_item.setTextAlignment(Qt.AlignCenter)
            self.breakdown_table.setItem(i, 2, sessions_item)

            # Water
            water_item = QTableWidgetItem(str(day['water']))
            water_item.setTextAlignment(Qt.AlignCenter)
            self.breakdown_table.setItem(i, 3, water_item)

            # Breaks
            breaks_item = QTableWidgetItem(str(day['breaks']))
            breaks_item.setTextAlignment(Qt.AlignCenter)
            self.breakdown_table.setItem(i, 4, breaks_item)

        self.breakdown_table.resizeColumnsToContents()
