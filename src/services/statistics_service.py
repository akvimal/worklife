"""Statistics service for calculating productivity metrics."""

from datetime import datetime, timedelta
from src.models.todo import Todo
from src.models.health_log import HealthLog
from src.models.pomodoro_session import PomodoroSession
from src.utils.constants import LOG_WATER, LOG_BREAK
from src.config import config


class StatisticsService:
    """Service for calculating and providing statistics."""

    @staticmethod
    def get_today_summary():
        """Get today's summary statistics."""
        # Todos
        all_todos = Todo.select()
        completed_todos = all_todos.where(Todo.completed == True).count()
        total_todos = all_todos.count()

        # Pomodoro sessions
        focus_time = PomodoroSession.get_today_focus_time()
        sessions_completed = PomodoroSession.get_today_completed_count()

        # Health
        water_count = HealthLog.get_today_water_count()
        break_count = HealthLog.get_today_break_count()

        # Goals
        water_goal = config.get('daily_water_goal', 8)
        break_goal = config.get('daily_break_goal', 8)

        water_percentage = min(100, int((water_count / water_goal) * 100)) if water_goal > 0 else 0
        break_percentage = min(100, int((break_count / break_goal) * 100)) if break_goal > 0 else 0

        return {
            'todos_completed': completed_todos,
            'todos_total': total_todos,
            'focus_time_minutes': focus_time,
            'sessions_completed': sessions_completed,
            'water_count': int(water_count),
            'water_goal': water_goal,
            'water_percentage': water_percentage,
            'break_count': break_count,
            'break_goal': break_goal,
            'break_percentage': break_percentage,
        }

    @staticmethod
    def get_weekly_summary():
        """Get weekly summary statistics."""
        week_ago = datetime.now() - timedelta(days=7)

        # Pomodoro sessions
        sessions = PomodoroSession.get_weekly_sessions()
        total_focus = sum([s.duration_minutes for s in sessions if s.completed and s.session_type == 'work'])
        total_sessions = sessions.where(
            (PomodoroSession.completed == True) &
            (PomodoroSession.session_type == 'work')
        ).count()

        # Health logs
        health_logs = HealthLog.get_weekly_summary()
        water_logs = [log for log in health_logs if log.log_type == LOG_WATER]
        break_logs = [log for log in health_logs if log.log_type == LOG_BREAK]

        total_water = sum([log.value for log in water_logs])
        total_breaks = len(break_logs)

        # Todos
        completed_todos = Todo.select().where(
            (Todo.completed == True) &
            (Todo.completed_at >= week_ago)
        ).count()

        return {
            'total_focus_minutes': total_focus,
            'total_sessions': total_sessions,
            'total_water': int(total_water),
            'total_breaks': total_breaks,
            'completed_todos': completed_todos,
            'avg_daily_focus': total_focus // 7,
            'avg_daily_sessions': total_sessions // 7,
        }

    @staticmethod
    def get_daily_breakdown(days=7):
        """Get daily breakdown for the past N days."""
        breakdown = []

        for i in range(days):
            date = datetime.now().date() - timedelta(days=i)
            date_start = datetime.combine(date, datetime.min.time())
            date_end = date_start + timedelta(days=1)

            # Pomodoro sessions for this day
            sessions = PomodoroSession.select().where(
                (PomodoroSession.start_time >= date_start) &
                (PomodoroSession.start_time < date_end) &
                (PomodoroSession.completed == True) &
                (PomodoroSession.session_type == 'work')
            )

            focus_minutes = sum([s.duration_minutes for s in sessions])
            session_count = sessions.count()

            # Health logs
            water_count = int(sum([log.value for log in HealthLog.get_logs_by_date(date, LOG_WATER)]))
            break_count = HealthLog.get_logs_by_date(date, LOG_BREAK).count()

            breakdown.append({
                'date': date.strftime('%Y-%m-%d'),
                'day_name': date.strftime('%a'),
                'focus_minutes': focus_minutes,
                'sessions': session_count,
                'water': water_count,
                'breaks': break_count,
            })

        return list(reversed(breakdown))

    @staticmethod
    def get_productivity_score():
        """Calculate a productivity score for today (0-100)."""
        summary = StatisticsService.get_today_summary()

        # Weight different factors
        todo_score = 0
        if summary['todos_total'] > 0:
            todo_score = (summary['todos_completed'] / summary['todos_total']) * 30

        session_score = min(30, summary['sessions_completed'] * 5)
        water_score = min(20, summary['water_percentage'] * 0.2)
        break_score = min(20, summary['break_percentage'] * 0.2)

        total_score = int(todo_score + session_score + water_score + break_score)

        return min(100, total_score)
