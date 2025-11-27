# Work Health Manager - Claude Code Context

## Project Overview

Work Health Manager is a Windows desktop application built with Python and PyQt5 that helps users maintain productivity and health during work sessions. It combines productivity tools (todo list, Pomodoro timer) with health features (break reminders, health tracking).

**Status**: Production-ready, fully functional application
**Target Platform**: Windows OS
**Python Version**: 3.8+
**Main Framework**: PyQt5

## Architecture

### Project Structure

```
src/
├── main.py                    # Application entry point
├── config.py                  # Configuration management
├── models/                    # Database layer (Peewee ORM)
│   ├── database.py            # DB connection and initialization
│   ├── todo.py                # Todo model
│   ├── health_log.py          # Health activity tracking
│   ├── settings.py            # Settings storage
│   └── pomodoro_session.py    # Pomodoro session tracking
├── ui/                        # User interface components
│   ├── main_window.py         # Main application window
│   ├── system_tray.py         # System tray integration
│   ├── todo_widget.py         # Todo list UI
│   ├── timer_widget.py        # Pomodoro timer UI
│   ├── health_widget.py       # Health tracking UI
│   ├── settings_dialog.py     # Settings configuration UI
│   └── statistics_widget.py   # Statistics dashboard
├── services/                  # Business logic layer
│   ├── reminder_service.py    # Break reminder scheduling
│   ├── timer_service.py       # Pomodoro timer logic
│   ├── notification_service.py # Notification management
│   └── statistics_service.py  # Statistics calculations
└── utils/                     # Utility functions
    ├── helpers.py             # Helper functions
    └── constants.py           # Application constants
```

### Design Patterns

1. **MVC Architecture**: Models (database), Views (UI widgets), Controllers (services)
2. **Service Layer Pattern**: Business logic separated from UI (services/)
3. **Observer Pattern**: Qt signals/slots for event-driven architecture
4. **Singleton Pattern**: Single database connection, config instance
5. **Separation of Concerns**: Clear boundaries between layers

## Key Technologies

- **PyQt5**: GUI framework with Qt5 bindings
- **Peewee**: Lightweight ORM for SQLite
- **SQLite**: Local database storage
- **schedule**: Job scheduling for reminders
- **plyer**: Cross-platform notifications
- **darkdetect**: System theme detection
- **pyinstaller**: Building standalone executables

## Coding Conventions

### Python Style
- Follow PEP 8 style guide
- Use type hints where beneficial
- Docstrings for classes and complex functions
- Keep functions small and focused

### PyQt5 Patterns
- Use signals/slots for communication between widgets
- Separate UI creation from business logic
- Thread-safe operations for background tasks
- Proper cleanup in destructors

### Database
- Use Peewee ORM, avoid raw SQL
- All models inherit from `BaseModel` in database.py
- Database location: `%APPDATA%\WorkHealthManager\workhealth.db`
- Use transactions for multiple operations

### Configuration
- Config stored in JSON: `%APPDATA%\WorkHealthManager\config.json`
- Access via `config` singleton from `src/config.py`
- Use `config.get(key, default)` and `config.set(key, value)`

## Important Considerations

### Thread Safety
- Reminder service runs in background thread
- Timer service uses QTimer (thread-safe)
- Database operations should be on main thread or use locks
- Use Qt signals to communicate from threads to UI

### Resource Management
- Always cleanup resources in destructors
- Close database connections on exit
- Stop background threads properly
- System tray persists when window is hidden

### Notification System
- Windows notifications via plyer library
- System tray notifications for less intrusive alerts
- All notifications can be disabled in settings
- Check notification settings before showing

### State Persistence
- Timer state saved to config on exit
- Settings auto-saved on change
- Database auto-commits unless in transaction
- Window geometry saved/restored

## Common Tasks

### Adding a New Feature

1. **Database Model** (if needed):
   - Add model in `src/models/`
   - Inherit from `BaseModel`
   - Run app to auto-create table

2. **Service Layer**:
   - Add business logic in `src/services/`
   - Use signals for UI updates
   - Keep logic testable and UI-independent

3. **UI Widget**:
   - Create widget in `src/ui/`
   - Connect to services via signals/slots
   - Apply theme-aware styling
   - Add to MainWindow tabs if needed

4. **Settings** (if configurable):
   - Add to settings dialog
   - Save to config.json
   - Provide sensible defaults

### Modifying UI Styling

- Light theme: `resources/styles/light.qss`
- Dark theme: `resources/styles/dark.qss`
- Use QSS (Qt Style Sheets) - similar to CSS
- Test both themes when making changes

### Adding Notifications

```python
from src.services.notification_service import NotificationService

# In your service/widget
self.notification_service.show_notification(
    title="Notification Title",
    message="Your message here",
    notification_type="info"  # info, warning, success
)
```

### Database Queries

```python
from src.models.todo import Todo
from datetime import datetime

# Create
todo = Todo.create(title="Task", priority="high")

# Read
todos = Todo.select().where(Todo.completed == False)

# Update
todo.completed = True
todo.save()

# Delete
todo.delete_instance()
```

## Testing

### Current State
- No automated tests yet (planned for future)
- Manual testing required
- Test on Windows 10/11

### Testing Checklist
- [ ] All UI tabs functional
- [ ] Timer starts/stops/pauses correctly
- [ ] Notifications appear (both types)
- [ ] Database persists data between runs
- [ ] Settings save and load correctly
- [ ] System tray icon and menu work
- [ ] Both themes apply correctly
- [ ] Window minimize/restore works
- [ ] Application closes cleanly

## Running & Building

### Development
```bash
# Activate virtual environment
venv\Scripts\activate

# Run application
python src/main.py
```

### Building Executable
```bash
# Create standalone .exe
pyinstaller --name="WorkHealthManager" --windowed --onefile src/main.py

# With custom icon (when available)
pyinstaller --name="WorkHealthManager" --windowed --onefile --icon=resources/icons/app_icon.ico src/main.py
```

### Startup on Windows Boot
- Use provided `start.bat` or `start_silent.vbs`
- See `WINDOWS_STARTUP_GUIDE.md` for details
- Silent mode prevents console window

## Troubleshooting

### Common Issues

1. **Database Locked**
   - Close all app instances
   - Remove lock file if present
   - Ensure no other process accessing DB

2. **Theme Not Loading**
   - Check .qss file exists in resources/styles/
   - Verify file path resolution
   - Default to light theme if missing

3. **Notifications Not Showing**
   - Check Windows notification settings
   - Verify plyer installation
   - Check app notification setting

4. **Timer Not Starting**
   - Check for error messages in console
   - Verify timer_service initialization
   - Ensure QTimer is created on main thread

## Future Enhancements

See PROJECT_SUMMARY.md for comprehensive list. Priority items:
- Unit tests for core functionality
- Screen time tracking with app detection
- Export data (CSV/JSON)
- Custom notification sounds
- Stretch exercise guides with animations
- Multi-user profiles

## Development Guidelines

### Before Making Changes
1. Read relevant code files first
2. Understand the existing architecture
3. Follow established patterns
4. Test both light and dark themes
5. Verify database migrations if needed

### Code Quality
- Keep functions under 50 lines when possible
- Use meaningful variable names
- Add comments for complex logic
- Avoid tight coupling between components
- Use dependency injection for services

### Security
- All data stored locally (no cloud)
- No network connections required
- No sensitive data collection
- Config files in user's AppData folder
- No credential storage

### Performance
- Lazy load widgets when possible
- Throttle UI updates
- Use background threads for long operations
- Minimize database queries
- Clean up resources promptly

## Quick Reference

### Key Files
- Entry point: `src/main.py`
- Main window: `src/ui/main_window.py`
- Database init: `src/models/database.py`
- Config: `src/config.py`
- Constants: `src/utils/constants.py`

### Database Tables
- `todos` - Todo items
- `health_logs` - Health activity records
- `pomodoro_sessions` - Timer sessions
- `settings` - Key-value settings store

### Configuration Keys
- `theme` - UI theme (light/dark/auto)
- `work_duration` - Pomodoro work time (minutes)
- `short_break_duration` - Short break time
- `long_break_duration` - Long break time
- `break_reminder_interval` - Regular break interval
- `eye_break_interval` - 20-20-20 rule interval
- `posture_check_interval` - Posture reminder interval
- `water_reminder_interval` - Water reminder interval
- `notifications_enabled` - Master notification toggle
- `daily_water_goal` - Target water glasses per day
- `daily_break_goal` - Target breaks per day

## Getting Help

- See README.md for basic usage
- See QUICKSTART.md for setup guide
- See PROJECT_SUMMARY.md for complete feature list
- See WINDOWS_STARTUP_GUIDE.md for startup configuration

## Notes for Claude Code

- This is a complete, working application
- All core features are implemented
- Focus on maintaining code quality when making changes
- Test thoroughly, especially UI and database interactions
- Respect the existing architecture and patterns
- Be cautious with database schema changes
- Always test both light and dark themes
