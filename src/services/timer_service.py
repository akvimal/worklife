"""Timer service for Pomodoro timer functionality."""

from datetime import datetime
from PyQt5.QtCore import QObject, QTimer, pyqtSignal
from src.config import config
from src.models.pomodoro_session import PomodoroSession


class TimerService(QObject):
    """Pomodoro timer service."""

    # Signals
    tick = pyqtSignal(int)  # Emits remaining seconds
    session_started = pyqtSignal(str, int)  # session_type, duration
    session_completed = pyqtSignal(str)  # session_type
    session_interrupted = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.timer = QTimer()
        self.timer.timeout.connect(self.on_tick)

        self.remaining_seconds = 0
        self.total_seconds = 0
        self.is_running = False
        self.current_session_type = None
        self.current_session = None
        self.sessions_completed = 0

        # Restore previous state if exists
        self.restore_state()

    def start_work_session(self):
        """Start a work session."""
        duration = config.get('work_duration', 25)
        self.start_session('work', duration)

    def start_short_break(self):
        """Start a short break."""
        duration = config.get('short_break', 5)
        self.start_session('short_break', duration)

    def start_long_break(self):
        """Start a long break."""
        duration = config.get('long_break', 15)
        self.start_session('long_break', duration)

    def start_session(self, session_type, duration_minutes):
        """Start a timer session."""
        self.current_session_type = session_type
        self.total_seconds = duration_minutes * 60
        self.remaining_seconds = self.total_seconds
        self.is_running = True

        # Create database record
        self.current_session = PomodoroSession.create_session(
            session_type=session_type,
            duration_minutes=duration_minutes
        )

        # Start timer
        self.timer.start(1000)  # 1 second interval

        self.session_started.emit(session_type, duration_minutes)
        self.tick.emit(self.remaining_seconds)

        # Save initial state
        self.save_state()

    def pause(self):
        """Pause the timer."""
        if self.is_running:
            self.timer.stop()
            self.is_running = False
            self.save_state()

    def resume(self):
        """Resume the timer."""
        if not self.is_running and self.remaining_seconds > 0:
            self.timer.start(1000)
            self.is_running = True
            self.save_state()

    def stop(self):
        """Stop and interrupt current session."""
        self.timer.stop()
        self.is_running = False

        if self.current_session:
            self.current_session.interrupt_session()

        self.session_interrupted.emit()
        self.reset()
        self.save_state()

    def on_tick(self):
        """Handle timer tick."""
        if self.remaining_seconds > 0:
            self.remaining_seconds -= 1
            self.tick.emit(self.remaining_seconds)

            # Save state every 10 seconds
            if self.remaining_seconds % 10 == 0:
                self.save_state()

            if self.remaining_seconds == 0:
                self.complete_session()
        else:
            self.timer.stop()

    def complete_session(self):
        """Complete the current session."""
        self.timer.stop()
        self.is_running = False

        if self.current_session:
            self.current_session.complete_session()

        # Increment sessions completed counter
        if self.current_session_type == 'work':
            self.sessions_completed += 1

        self.session_completed.emit(self.current_session_type)
        self.reset()

        # Clear saved state
        self.save_state()

    def reset(self):
        """Reset timer state."""
        self.remaining_seconds = 0
        self.current_session_type = None
        self.current_session = None

    def get_remaining_time(self):
        """Get remaining time as (minutes, seconds)."""
        minutes = self.remaining_seconds // 60
        seconds = self.remaining_seconds % 60
        return minutes, seconds

    def get_progress_percentage(self):
        """Get completion progress as percentage."""
        if self.total_seconds == 0:
            return 0
        return int(((self.total_seconds - self.remaining_seconds) / self.total_seconds) * 100)

    def is_timer_running(self):
        """Check if timer is running."""
        return self.is_running

    def get_sessions_completed_today(self):
        """Get number of completed sessions today."""
        return PomodoroSession.get_today_completed_count()

    def save_state(self):
        """Save the current timer state to config."""
        if self.is_running or self.remaining_seconds > 0:
            state = {
                'remaining_seconds': self.remaining_seconds,
                'total_seconds': self.total_seconds,
                'is_running': self.is_running,
                'current_session_type': self.current_session_type,
                'saved_at': datetime.now().isoformat(),
            }
            config.set('timer_state', state)
        else:
            # Clear saved state if timer is not running
            config.set('timer_state', None)

    def restore_state(self):
        """Restore timer state from config."""
        state = config.get('timer_state')
        if not state:
            return

        try:
            # Check if saved state is from today (don't restore old sessions)
            saved_at = datetime.fromisoformat(state.get('saved_at', ''))
            now = datetime.now()

            # Only restore if saved within the last 2 hours
            time_diff = (now - saved_at).total_seconds()
            if time_diff > 7200:  # 2 hours
                config.set('timer_state', None)
                return

            # Restore state
            self.remaining_seconds = state.get('remaining_seconds', 0)
            self.total_seconds = state.get('total_seconds', 0)
            self.current_session_type = state.get('current_session_type')
            was_running = state.get('is_running', False)

            # Adjust remaining time based on elapsed time
            elapsed = int(time_diff)
            self.remaining_seconds = max(0, self.remaining_seconds - elapsed)

            if self.remaining_seconds > 0 and was_running:
                # Resume the timer
                self.is_running = True
                self.timer.start(1000)

                # Recreate session in database
                duration_minutes = self.total_seconds // 60
                self.current_session = PomodoroSession.create_session(
                    session_type=self.current_session_type,
                    duration_minutes=duration_minutes
                )

                # Emit signals to update UI
                self.session_started.emit(self.current_session_type, duration_minutes)
                self.tick.emit(self.remaining_seconds)
            else:
                # Timer expired while app was closed
                config.set('timer_state', None)

        except Exception as e:
            print(f"Error restoring timer state: {e}")
            config.set('timer_state', None)
