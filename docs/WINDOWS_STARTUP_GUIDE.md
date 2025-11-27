# Windows Startup Guide - Work Health Manager

## Quick Start Methods

### Method 1: Double-Click Launch Files (Easiest)

#### Option A: With Console (for debugging)
1. Double-click `start.bat`
2. The app will launch with a console window showing any errors
3. Keep the console window open while using the app

#### Option B: Silent Launch (No Console)
1. Double-click `start_silent.vbs`
2. The app launches without any console window
3. Look for the system tray icon in the bottom-right corner

### Method 2: Create Desktop Shortcut

#### For Console Version:
1. Right-click on `start.bat`
2. Select "Create shortcut"
3. Drag the shortcut to your Desktop
4. Rename it to "Work Health Manager"
5. (Optional) Right-click the shortcut → Properties → Change Icon

#### For Silent Version:
1. Right-click on `start_silent.vbs`
2. Select "Create shortcut"
3. Drag the shortcut to your Desktop
4. Rename it to "Work Health Manager"

### Method 3: Pin to Taskbar

1. Create a shortcut using Method 2
2. Right-click the shortcut
3. Select "Pin to taskbar"
4. The app will now be accessible from your taskbar

### Method 4: Add to Startup (Auto-start with Windows)

#### Option A: Via Startup Folder
1. Press `Win + R`
2. Type: `shell:startup` and press Enter
3. Create a shortcut to `start_silent.vbs` in this folder
4. The app will now start automatically when Windows starts

#### Option B: Via Task Scheduler (More Control)
1. Open Task Scheduler (search in Start menu)
2. Click "Create Basic Task"
3. Name: "Work Health Manager"
4. Trigger: "When I log on"
5. Action: "Start a program"
6. Program: Browse to `D:\workspace\worklife\start_silent.vbs`
7. Finish

## Timer Persistence Feature

### NEW: Timer State is Now Saved!

The timer now automatically saves its state and will restore when you restart the app:

**How it works:**
- Timer state is saved every 10 seconds while running
- State is saved when you pause, stop, or close the app
- When you restart the app within 2 hours, the timer will resume
- The timer automatically adjusts for the time the app was closed

**Example:**
1. Start a 25-minute work session
2. Close the app after 10 minutes
3. Reopen the app 5 minutes later
4. Timer will resume with 10 minutes remaining (25 - 10 - 5 = 10)

**Notes:**
- Only restores sessions from the last 2 hours
- Older sessions are automatically cleared
- If timer expired while app was closed, it won't restore

## File Locations

### Application Files
- **Main App**: `D:\workspace\worklife\src\main.py`
- **Launcher (Console)**: `D:\workspace\worklife\start.bat`
- **Launcher (Silent)**: `D:\workspace\worklife\start_silent.vbs`

### Data Files (Created on First Run)
- **Database**: `C:\Users\[YourUsername]\AppData\Roaming\WorkHealthManager\workhealth.db`
- **Configuration**: `C:\Users\[YourUsername]\AppData\Roaming\WorkHealthManager\config.json`
- **Timer State**: Saved in config.json as "timer_state"

## Troubleshooting

### App Won't Start
1. Make sure virtual environment is set up:
   ```
   python -m venv venv
   ```
2. Install dependencies:
   ```
   venv\Scripts\pip install -r requirements.txt
   ```
3. Try running with console version (`start.bat`) to see error messages

### System Tray Icon Not Showing
1. Check Windows notification area settings
2. Make sure "Work Health Manager" is set to "Show icon and notifications"
3. Path: Settings → Personalization → Taskbar → Notification area

### Timer Not Restoring
1. Check if more than 2 hours passed since closing
2. Look at `config.json` for "timer_state" entry
3. If corrupted, delete the "timer_state" entry or entire config.json

### App Runs But Window Doesn't Show
1. The app might be minimized to tray
2. Look for the system tray icon in bottom-right corner
3. Click the icon to show the window
4. Check Settings → "Close to tray" option

### Multiple Instances Running
1. Open Task Manager (Ctrl+Shift+Esc)
2. Look for "python.exe" or "pythonw.exe" processes
3. End all instances before starting again
4. Or use: `taskkill /F /IM python.exe /IM pythonw.exe`

## Command Line Usage

If you prefer command line:

### Activate Virtual Environment
```cmd
cd D:\workspace\worklife
venv\Scripts\activate
```

### Run Application
```cmd
set PYTHONPATH=%CD%
python src\main.py
```

### Run in Background (No Console)
```cmd
set PYTHONPATH=%CD%
pythonw src\main.py
```

## Building Standalone Executable

To create a single .exe file that doesn't require Python:

```cmd
cd D:\workspace\worklife
venv\Scripts\activate
pyinstaller --name="WorkHealthManager" --windowed --onefile src\main.py
```

The executable will be in the `dist` folder.

**Note:** The executable will be ~30-50 MB but won't require Python installation.

## Recommended Setup for Daily Use

1. **Use Silent Launcher**: Double-click `start_silent.vbs`
2. **Add to Startup**: Place shortcut in startup folder
3. **Pin to Taskbar**: For easy access
4. **Configure Settings**: Set your preferred intervals and goals
5. **Enable All Reminders**: For maximum productivity and health

## Uninstalling

To remove the application:

1. Remove shortcuts (Desktop, Taskbar, Startup folder)
2. Delete the application folder: `D:\workspace\worklife`
3. (Optional) Delete data folder: `C:\Users\[YourUsername]\AppData\Roaming\WorkHealthManager`

## Getting Help

If you encounter issues:
1. Run `start.bat` to see error messages
2. Check `config.json` for configuration issues
3. Delete `config.json` to reset to defaults
4. Delete `workhealth.db` to reset all data

---

**Enjoy your productivity and health tracking!** 🚀
