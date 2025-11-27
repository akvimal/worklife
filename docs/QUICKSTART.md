# Work Health Manager - Quick Start Guide

## Installation

### 1. Create Virtual Environment

```bash
python -m venv venv
```

### 2. Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

```bash
python src/main.py
```

## Features Overview

### 1. Dashboard
- View today's productivity score
- See daily and weekly summaries
- Track focus time, completed todos, and health metrics
- View 7-day breakdown of activities

### 2. Todo List
- Add, edit, and delete tasks
- Set priorities (High, Medium, Low)
- Set due dates
- Filter by: All, Today, This Week, Completed
- Color-coded priorities for easy visibility

### 3. Pomodoro Timer
- 25-minute work sessions (customizable)
- 5-minute short breaks (customizable)
- 15-minute long breaks (customizable)
- Visual progress indicator
- Session completion tracking
- Notifications when sessions complete

### 4. Health Tracking
- Water intake tracker with daily goals
- Break counter with progress bars
- Posture check logging
- Exercise/stretch tracking
- Activity log showing recent health activities

### 5. Break Reminders
- Regular break reminders (default: every 30 minutes)
- Eye break - 20-20-20 rule (every 20 minutes)
- Posture check reminders (every 45 minutes)
- Water reminders (every 60 minutes)
- All intervals are customizable in settings

### 6. System Tray Integration
- Minimize to system tray
- Quick actions from tray menu
- Notifications appear from tray icon
- Close to tray option (configurable)

## Configuration

### Settings Access
- Click "Settings" button in the header
- Or use menu: File → Settings

### Available Settings

**Timer Settings:**
- Work duration (1-60 minutes)
- Short break duration (1-30 minutes)
- Long break duration (1-60 minutes)
- Auto-start options

**Reminder Settings:**
- Enable/disable each reminder type
- Customize intervals for all reminders
- Break, eye, posture, and water reminders

**Notification Settings:**
- Enable/disable notifications
- Enable/disable notification sounds

**Application Settings:**
- Start with Windows (requires setup)
- Minimize to tray
- Close to tray
- Theme selection (Light, Dark, Auto)

**Health Goals:**
- Daily water intake goal (glasses)
- Daily break goal (number of breaks)

## Keyboard Shortcuts

- **Ctrl+Q** - Quit application (when window is focused)
- Double-click system tray icon to show/hide window

## Tips

1. **First Time Setup**: Configure your preferences in Settings before starting
2. **Pomodoro Technique**: Start with the default 25-minute work sessions
3. **Health Goals**: Set realistic daily goals for water and breaks
4. **Break Reminders**: Enable at least break and eye reminders for better health
5. **System Tray**: Keep the app in system tray for continuous reminders
6. **Dark Mode**: Try dark theme for evening work sessions (Settings → Theme → Dark)

## Troubleshooting

### Database Location
- Windows: `%APPDATA%\WorkHealthManager\workhealth.db`
- Configuration: `%APPDATA%\WorkHealthManager\config.json`

### Reset Settings
Delete the config.json file to reset all settings to defaults.

### Database Issues
If you encounter database errors, delete the workhealth.db file to start fresh.

## Building Executable

To create a standalone .exe file:

```bash
pyinstaller --name="WorkHealthManager" --windowed --onefile src/main.py
```

The executable will be in the `dist` folder.

## Next Steps

1. Run the application
2. Configure your settings
3. Add some todos
4. Start your first Pomodoro session
5. Let the reminders help you stay healthy!

## Support

For issues or feature requests, please check the README.md file.

---

**Enjoy staying productive and healthy!**
