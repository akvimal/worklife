"""Application constants."""

# Application Info
APP_NAME = "Work Health Manager"
APP_VERSION = "1.0.0"
ORGANIZATION = "WorkHealthApp"

# Database
DB_NAME = "workhealth.db"

# Timer Defaults (in minutes)
DEFAULT_WORK_DURATION = 25
DEFAULT_SHORT_BREAK = 5
DEFAULT_LONG_BREAK = 15
DEFAULT_BREAK_REMINDER = 30
DEFAULT_EYE_BREAK = 20  # 20-20-20 rule
DEFAULT_POSTURE_CHECK = 45
DEFAULT_WATER_REMINDER = 60

# Priority Levels
PRIORITY_HIGH = "High"
PRIORITY_MEDIUM = "Medium"
PRIORITY_LOW = "Low"

# Health Log Types
LOG_WATER = "water"
LOG_BREAK = "break"
LOG_POSTURE = "posture"
LOG_EXERCISE = "exercise"

# Reminder Messages
MSG_BREAK_TIME = "Time for a break! Stand up and stretch."
MSG_EYE_BREAK = "Eye break! Look at something 20 feet away for 20 seconds."
MSG_POSTURE_CHECK = "Check your posture! Are you sitting correctly?"
MSG_WATER_REMINDER = "Time to drink water! Stay hydrated."

# UI Constants
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
MIN_WINDOW_WIDTH = 600
MIN_WINDOW_HEIGHT = 400

# Colors
COLOR_HIGH_PRIORITY = "#e74c3c"  # Red - high contrast
COLOR_MEDIUM_PRIORITY = "#f39c12"  # Orange - better visibility
COLOR_LOW_PRIORITY = "#3498db"  # Blue - good contrast
COLOR_COMPLETED = "#95a5a6"  # Gray - muted
