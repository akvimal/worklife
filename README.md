# Work Health Manager

A desktop application for Windows to help manage work and maintain health.

## Features

- **Break Reminders**: Configurable reminders to take breaks (every 30 min, 20-20-20 eye rule, posture checks)
- **Todo List**: Organize tasks with priorities and due dates
- **Pomodoro Timer**: Focus mode with 25-minute work sessions and breaks
- **Health Tracking**: Water intake, screen time, and break compliance
- **Daily Summary**: Statistics and insights about your work day
- **System Tray Integration**: Minimize to tray and stay productive

## Installation

### Requirements
- Python 3.8 or higher
- Windows OS

### Setup

1. Create a virtual environment:
```bash
python -m venv venv
```

2. Activate the virtual environment:
```bash
# Windows
venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the application:
```bash
python src/main.py
```

## Building Executable

**Quick build:**
```bash
build.bat
```

**For detailed instructions**, including troubleshooting antivirus issues and startup configuration, see:
- `README_BUILD.md` - Quick start and current status
- `BUILD_AND_DEPLOY.md` - Complete technical guide
- `EXECUTABLE_GUIDE.md` - User and developer reference

**Auto-start on Windows:**
```bash
install_startup.bat    # Add to startup
uninstall_startup.bat  # Remove from startup
```

## Configuration

Settings are stored in:
- Windows: `%APPDATA%\WorkHealthManager\config.json`
- Database: `%APPDATA%\WorkHealthManager\workhealth.db`

## Features Details

### Break Reminders
- Regular breaks (default: every 30 minutes)
- Eye breaks - 20-20-20 rule (every 20 minutes)
- Posture checks (every 45 minutes)
- Water reminders (every 60 minutes)

### Todo List
- Add, edit, delete tasks
- Set priorities (High, Medium, Low)
- Due dates
- Filter by today, this week, completed

### Pomodoro Timer
- 25 minutes work sessions
- 5 minutes short breaks
- 15 minutes long breaks (after 4 sessions)
- Customizable durations

### Health Tracking
- Water intake counter
- Break compliance tracking
- Screen time monitoring
- Daily and weekly statistics

## License

MIT License

## Author

Your Name
