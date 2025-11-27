# Services & Business Logic Guide

## Overview

Services contain business logic separated from UI and database layers. They handle:
- Scheduling and timing
- Notifications
- Statistics calculations
- Background operations

## Service Architecture

### Services Location
All services in `src/services/` directory:

1. **NotificationService** - Manages notifications
2. **ReminderService** - Schedules break reminders
3. **TimerService** - Pomodoro timer logic
4. **StatisticsService** - Data analysis and statistics

### Service Initialization

Services are initialized in `src/main.py`:

```python
class WorkHealthApp(QApplication):
    def init_services(self):
        # Notification service
        self.notification_service = NotificationService(self.system_tray)

        # Timer service
        self.timer_service = TimerService()

        # Reminder service (with dependencies)
        self.reminder_service = ReminderService(self.notification_service)
        self.reminder_service.start()
```

## NotificationService

**Purpose**: Centralized notification management

**Location**: `src/services/notification_service.py`

### Basic Usage

```python
from src.services.notification_service import NotificationService

service = NotificationService(system_tray_instance)

# Show notification
service.show_notification(
    title="Break Time",
    message="Time to take a 5-minute break!",
    notification_type="info"  # info, warning, success, error
)
```

### Implementation Pattern

```python
from PyQt5.QtCore import QObject
from plyer import notification as plyer_notification

class NotificationService(QObject):
    def __init__(self, system_tray):
        super().__init__()
        self.system_tray = system_tray

    def show_notification(self, title, message, notification_type="info"):
        """Show notification via system tray and OS."""
        if not self._notifications_enabled():
            return

        # System tray notification
        self.system_tray.showMessage(
            title,
            message,
            self._get_icon(notification_type),
            3000  # Duration in ms
        )

        # OS notification (Windows toast)
        try:
            plyer_notification.notify(
                title=title,
                message=message,
                app_name="Work Health Manager",
                timeout=5
            )
        except:
            pass  # Fallback if plyer fails

    def _notifications_enabled(self):
        """Check if notifications are enabled in settings."""
        from src.config import config
        return config.get('notifications_enabled', True)
```

### Notification Types

- **info**: General information (blue icon)
- **success**: Success messages (green icon)
- **warning**: Warnings (yellow icon)
- **error**: Error messages (red icon)

## ReminderService

**Purpose**: Schedule periodic break reminders

**Location**: `src/services/reminder_service.py`

### How It Works

- Runs in background thread
- Uses `schedule` library for job scheduling
- Emits signals when reminder is due
- Configurable intervals from settings

### Implementation

```python
import threading
import time
import schedule
from PyQt5.QtCore import QObject, pyqtSignal

class ReminderService(QObject):
    reminder_triggered = pyqtSignal(str, str)  # type, message

    def __init__(self, notification_service):
        super().__init__()
        self.notification_service = notification_service
        self.running = False
        self.thread = None
        self.setup_reminders()

    def setup_reminders(self):
        """Setup scheduled reminders from config."""
        from src.config import config

        # Clear existing jobs
        schedule.clear()

        # Regular break reminder
        interval = config.get('break_reminder_interval', 30)
        schedule.every(interval).minutes.do(self.trigger_break_reminder)

        # Eye break (20-20-20 rule)
        eye_interval = config.get('eye_break_interval', 20)
        schedule.every(eye_interval).minutes.do(self.trigger_eye_break)

        # Posture check
        posture_interval = config.get('posture_check_interval', 45)
        schedule.every(posture_interval).minutes.do(self.trigger_posture_check)

        # Water reminder
        water_interval = config.get('water_reminder_interval', 60)
        schedule.every(water_interval).minutes.do(self.trigger_water_reminder)

    def start(self):
        """Start reminder service in background thread."""
        if self.running:
            return

        self.running = True
        self.thread = threading.Thread(target=self._run_scheduler, daemon=True)
        self.thread.start()

    def stop(self):
        """Stop reminder service."""
        self.running = False
        if self.thread:
            self.thread.join(timeout=2)

    def _run_scheduler(self):
        """Background thread loop."""
        while self.running:
            schedule.run_pending()
            time.sleep(1)

    def trigger_break_reminder(self):
        """Triggered by scheduler."""
        self.reminder_triggered.emit('break', 'Take a break!')
        self.notification_service.show_notification(
            "Break Time",
            "Time to take a short break and stretch!",
            "info"
        )

    # Similar methods for other reminder types...
```

### Adding New Reminder Type

1. Add setting for interval in config
2. Add job in `setup_reminders()`
3. Create trigger method
4. Emit signal and show notification

```python
def setup_reminders(self):
    # ... existing reminders ...

    # New custom reminder
    custom_interval = config.get('custom_reminder_interval', 120)
    schedule.every(custom_interval).minutes.do(self.trigger_custom_reminder)

def trigger_custom_reminder(self):
    self.reminder_triggered.emit('custom', 'Custom reminder!')
    self.notification_service.show_notification(
        "Custom Reminder",
        "Your custom reminder message",
        "info"
    )
```

### Refreshing Reminders

When settings change:
```python
reminder_service.setup_reminders()  # Re-read config and reschedule
```

## TimerService

**Purpose**: Pomodoro timer logic and state management

**Location**: `src/services/timer_service.py`

### Timer States

- **idle**: Not running
- **running**: Active timer
- **paused**: Temporarily stopped
- **completed**: Timer finished

### Timer Types

- **work**: Work session (default 25 min)
- **short_break**: Short break (default 5 min)
- **long_break**: Long break after 4 work sessions (default 15 min)

### Implementation

```python
from PyQt5.QtCore import QObject, pyqtSignal, QTimer
from datetime import datetime

class TimerService(QObject):
    # Signals
    timer_started = pyqtSignal(str, int)  # type, duration
    timer_stopped = pyqtSignal()
    timer_paused = pyqtSignal()
    timer_resumed = pyqtSignal()
    timer_completed = pyqtSignal(str)  # type
    tick = pyqtSignal(int)  # remaining seconds

    def __init__(self):
        super().__init__()
        self.state = 'idle'
        self.timer_type = None
        self.duration_seconds = 0
        self.remaining_seconds = 0
        self.session_count = 0

        # QTimer for countdown
        self.timer = QTimer()
        self.timer.timeout.connect(self._on_tick)

    def start_timer(self, timer_type, duration_minutes=None):
        """Start a new timer session."""
        if duration_minutes is None:
            duration_minutes = self._get_default_duration(timer_type)

        self.timer_type = timer_type
        self.duration_seconds = duration_minutes * 60
        self.remaining_seconds = self.duration_seconds
        self.state = 'running'
        self.start_time = datetime.now()

        # Start 1-second interval timer
        self.timer.start(1000)

        self.timer_started.emit(timer_type, duration_minutes)

    def pause_timer(self):
        """Pause running timer."""
        if self.state == 'running':
            self.timer.stop()
            self.state = 'paused'
            self.timer_paused.emit()

    def resume_timer(self):
        """Resume paused timer."""
        if self.state == 'paused':
            self.timer.start(1000)
            self.state = 'running'
            self.timer_resumed.emit()

    def stop_timer(self):
        """Stop and reset timer."""
        self.timer.stop()
        self._save_session(interrupted=True)
        self._reset()
        self.timer_stopped.emit()

    def _on_tick(self):
        """Called every second."""
        self.remaining_seconds -= 1
        self.tick.emit(self.remaining_seconds)

        if self.remaining_seconds <= 0:
            self._timer_complete()

    def _timer_complete(self):
        """Handle timer completion."""
        self.timer.stop()
        self.state = 'completed'

        # Update session count
        if self.timer_type == 'work':
            self.session_count += 1

        # Save to database
        self._save_session(completed=True)

        self.timer_completed.emit(self.timer_type)

    def _save_session(self, completed=False, interrupted=False):
        """Save session to database."""
        from src.models.pomodoro_session import PomodoroSession

        if not hasattr(self, 'start_time'):
            return

        PomodoroSession.create(
            session_type=self.timer_type,
            start_time=self.start_time,
            end_time=datetime.now(),
            duration_minutes=self.duration_seconds // 60,
            completed=completed,
            interrupted=interrupted
        )

    def _reset(self):
        """Reset timer state."""
        self.state = 'idle'
        self.timer_type = None
        self.remaining_seconds = 0

    def _get_default_duration(self, timer_type):
        """Get default duration from config."""
        from src.config import config
        defaults = {
            'work': config.get('work_duration', 25),
            'short_break': config.get('short_break_duration', 5),
            'long_break': config.get('long_break_duration', 15)
        }
        return defaults.get(timer_type, 25)

    def get_next_break_type(self):
        """Determine if next break should be short or long."""
        if self.session_count % 4 == 0:
            return 'long_break'
        return 'short_break'
```

### Using TimerService in UI

```python
class TimerWidget(QWidget):
    def __init__(self, timer_service):
        super().__init__()
        self.timer_service = timer_service

        # Connect signals
        self.timer_service.tick.connect(self.update_display)
        self.timer_service.timer_completed.connect(self.on_timer_completed)

    def start_work_session(self):
        self.timer_service.start_timer('work', duration_minutes=25)

    def update_display(self, remaining_seconds):
        minutes = remaining_seconds // 60
        seconds = remaining_seconds % 60
        self.time_label.setText(f"{minutes:02d}:{seconds:02d}")

    def on_timer_completed(self, timer_type):
        if timer_type == 'work':
            # Suggest break
            break_type = self.timer_service.get_next_break_type()
            # Show notification or dialog
```

## StatisticsService

**Purpose**: Calculate and aggregate statistics

**Location**: `src/services/statistics_service.py`

### Functionality

- Daily statistics
- Weekly summaries
- Productivity scores
- Trend analysis

### Implementation

```python
from datetime import datetime, timedelta
from src.models.todo import Todo
from src.models.health_log import HealthLog
from src.models.pomodoro_session import PomodoroSession

class StatisticsService:
    @staticmethod
    def get_daily_stats(date=None):
        """Get statistics for a specific day."""
        if date is None:
            date = datetime.now().date()

        day_start = datetime.combine(date, datetime.min.time())
        day_end = datetime.combine(date, datetime.max.time())

        # Todos completed
        todos_completed = (
            Todo.select()
            .where(
                (Todo.completed_at >= day_start) &
                (Todo.completed_at <= day_end)
            )
            .count()
        )

        # Focus time (completed work sessions)
        focus_time = (
            PomodoroSession.select()
            .where(
                (PomodoroSession.start_time >= day_start) &
                (PomodoroSession.start_time <= day_end) &
                (PomodoroSession.session_type == 'work') &
                (PomodoroSession.completed == True)
            )
            .count()
        ) * 25  # 25 minutes per session

        # Health metrics
        water_intake = StatisticsService._get_health_metric(
            'water', day_start, day_end
        )
        breaks_taken = StatisticsService._get_health_metric(
            'break', day_start, day_end
        )

        return {
            'todos_completed': todos_completed,
            'focus_time_minutes': focus_time,
            'water_intake': water_intake,
            'breaks_taken': breaks_taken
        }

    @staticmethod
    def get_weekly_stats():
        """Get statistics for current week."""
        today = datetime.now().date()
        week_start = today - timedelta(days=today.weekday())

        daily_stats = []
        for i in range(7):
            date = week_start + timedelta(days=i)
            stats = StatisticsService.get_daily_stats(date)
            stats['date'] = date
            daily_stats.append(stats)

        return daily_stats

    @staticmethod
    def calculate_productivity_score(stats):
        """Calculate productivity score (0-100)."""
        score = 0

        # Todos completed (40 points max)
        score += min(stats['todos_completed'] * 5, 40)

        # Focus time (30 points max) - 120 min = full points
        score += min(stats['focus_time_minutes'] / 4, 30)

        # Health metrics (30 points total)
        # Water intake (15 points) - 8 glasses = full
        score += min(stats['water_intake'] * 2, 15)
        # Breaks (15 points) - 8 breaks = full
        score += min(stats['breaks_taken'] * 2, 15)

        return min(int(score), 100)

    @staticmethod
    def _get_health_metric(log_type, start_time, end_time):
        """Get health metric count for date range."""
        from peewee import fn

        result = (
            HealthLog.select(fn.SUM(HealthLog.value))
            .where(
                (HealthLog.log_type == log_type) &
                (HealthLog.timestamp >= start_time) &
                (HealthLog.timestamp <= end_time)
            )
            .scalar()
        )

        return result or 0
```

### Using Statistics in UI

```python
from src.services.statistics_service import StatisticsService

# Get today's stats
stats = StatisticsService.get_daily_stats()
productivity = StatisticsService.calculate_productivity_score(stats)

# Display
print(f"Productivity Score: {productivity}/100")
print(f"Todos Completed: {stats['todos_completed']}")
print(f"Focus Time: {stats['focus_time_minutes']} minutes")

# Get weekly data
weekly = StatisticsService.get_weekly_stats()
for day in weekly:
    print(f"{day['date']}: {day['todos_completed']} todos")
```

## Service Communication

### Service → UI (Signals)

Services emit signals, UI connects to them:

```python
# In service
class MyService(QObject):
    data_ready = pyqtSignal(dict)

    def process_data(self):
        result = {'status': 'complete'}
        self.data_ready.emit(result)

# In UI
service.data_ready.connect(self.on_data_ready)

def on_data_ready(self, result):
    # Update UI
    pass
```

### UI → Service (Method Calls)

UI calls service methods directly:

```python
# In UI
self.timer_service.start_timer('work', 25)
self.notification_service.show_notification("Title", "Message")
```

### Service → Service

Pass service dependencies via constructor:

```python
class ReminderService:
    def __init__(self, notification_service):
        self.notification_service = notification_service

    def trigger_reminder(self):
        self.notification_service.show_notification(...)
```

## Best Practices

### 1. Keep Services Stateless When Possible

Prefer pure functions for calculations:
```python
@staticmethod
def calculate_score(data):
    # No instance state needed
    return score
```

### 2. Use Signals for Async Communication

Don't:
```python
def process_data(self):
    result = self.calculate()
    self.ui_widget.update_display(result)  # Direct coupling
```

Do:
```python
data_ready = pyqtSignal(dict)

def process_data(self):
    result = self.calculate()
    self.data_ready.emit(result)  # Loose coupling
```

### 3. Handle Errors Gracefully

```python
def show_notification(self, title, message):
    try:
        plyer_notification.notify(
            title=title,
            message=message,
            app_name="Work Health Manager"
        )
    except Exception as e:
        # Log error but don't crash
        print(f"Notification error: {e}")
        # Fallback to system tray only
        self.system_tray.showMessage(title, message)
```

### 4. Make Services Testable

Separate logic from dependencies:
```python
# Testable
def calculate_productivity(todos, focus_time, water, breaks):
    score = todos * 5 + focus_time / 4 + water * 2 + breaks * 2
    return min(score, 100)

# Service wrapper
def get_productivity_score(self):
    stats = self.get_daily_stats()
    return self.calculate_productivity(
        stats['todos'],
        stats['focus_time'],
        stats['water'],
        stats['breaks']
    )
```

### 5. Clean Up Resources

```python
class MyService(QObject):
    def __init__(self):
        self.timer = QTimer()
        self.thread = None

    def stop(self):
        """Clean shutdown."""
        if self.timer:
            self.timer.stop()
        if self.thread:
            self.thread.join()
```

## Thread Safety

### Safe: QTimer

```python
# QTimer is thread-safe with Qt event loop
self.timer = QTimer()
self.timer.timeout.connect(self.on_timeout)
self.timer.start(1000)
```

### Unsafe: Direct UI Updates from Thread

Don't:
```python
def background_thread(self):
    while self.running:
        # WRONG - UI update from thread!
        self.label.setText("Update")
```

Do:
```python
update_signal = pyqtSignal(str)

def background_thread(self):
    while self.running:
        self.update_signal.emit("Update")

# In __init__
self.update_signal.connect(self.update_label)

def update_label(self, text):
    self.label.setText(text)  # Safe - on main thread
```

### Database from Threads

Use locks or run DB operations on main thread:
```python
import threading

db_lock = threading.Lock()

def save_from_thread(self):
    with db_lock:
        # Safe database operation
        Todo.create(title="Task")
```

## Quick Reference

### Creating a New Service

1. Create file in `src/services/`
2. Inherit from `QObject` if using signals
3. Define signals at class level
4. Implement business logic
5. Add initialization in `main.py`
6. Connect to UI widgets

### Common Signal Patterns

```python
from PyQt5.QtCore import pyqtSignal

# No parameters
completed = pyqtSignal()

# Single parameter
progress = pyqtSignal(int)

# Multiple parameters
data_ready = pyqtSignal(str, dict, bool)

# Emit
self.completed.emit()
self.progress.emit(50)
self.data_ready.emit("status", {}, True)
```
