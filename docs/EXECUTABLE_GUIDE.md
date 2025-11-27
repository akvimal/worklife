# Work Health Manager - Executable Quick Guide

## For End Users (Non-Technical)

### Running the Application

1. **Locate the Application**
   - Find the `WorkHealthManager` folder
   - Open it to see `WorkHealthManager.exe`

2. **Start the Application**
   - Double-click `WorkHealthManager.exe`
   - The application will open in a new window
   - An icon will appear in your system tray (bottom-right of screen)

3. **Using the Application**
   - The main window has several tabs:
     - **Todo**: Manage your tasks
     - **Timer**: Pomodoro timer for focused work
     - **Health**: Track water, breaks, and posture
     - **Statistics**: View your productivity stats
   - Settings can be accessed from the menu bar

4. **System Tray**
   - When you close the window, the app minimizes to the system tray
   - Right-click the tray icon to:
     - Show the main window
     - Exit the application

### Auto-Start on Windows Login

**To enable auto-start:**
1. Find `install_startup.bat` in the application folder
2. Double-click it
3. Click "Yes" when prompted
4. The app will now start automatically when you log in to Windows

**To disable auto-start:**
1. Find `uninstall_startup.bat` in the application folder
2. Double-click it
3. Click "Yes" when prompted

### Data Storage

Your data is stored safely on your computer:
- **Location**: `C:\Users\[YourName]\AppData\Roaming\WorkHealthManager\`
- **Database**: `workhealth.db` (contains your todos, health logs, etc.)
- **Settings**: `config.json` (your preferences)

**Backup your data:**
- Copy the entire `WorkHealthManager` folder from the location above
- Store it somewhere safe (external drive, cloud storage)

**Restore your data:**
- Copy your backup back to the same location
- Restart the application

### Troubleshooting

**Application won't start:**
- Check if antivirus is blocking it
- Try running as administrator (right-click exe → Run as administrator)
- Make sure the entire folder structure is intact

**Missing features or errors:**
- Delete `%APPDATA%\WorkHealthManager\config.json`
- Restart the application (will reset to defaults)

**Can't find system tray icon:**
- Look in the overflow area (small arrow in system tray)
- Click it to expand hidden icons

### Uninstalling

1. Remove from startup (run `uninstall_startup.bat`)
2. Delete the `WorkHealthManager` folder
3. (Optional) Delete your data: `%APPDATA%\WorkHealthManager\`

---

## For Developers/IT

### Building from Source

See `BUILD_AND_DEPLOY.md` for complete instructions.

**Quick build:**
```bash
build.bat
```

### Distribution

**Package contents:**
- `dist/WorkHealthManager/` - Complete application folder
- `WorkHealthManager.exe` - Main executable
- `resources/` - Themes and resources
- Various DLLs - Required dependencies

**To distribute:**
1. ZIP the entire `dist/WorkHealthManager/` folder
2. Send to end users
3. Users extract and run `WorkHealthManager.exe`

### System Requirements

- **OS**: Windows 10 or later (Windows 11 recommended)
- **RAM**: Minimal (50-100 MB)
- **Disk**: ~200 MB for application
- **Python**: Not required (standalone executable)

### Configuration

**Default settings:**
- Work session: 25 minutes
- Short break: 5 minutes
- Long break: 15 minutes
- Break reminder: Every 30 minutes
- Eye break: Every 20 minutes
- Posture check: Every 45 minutes
- Water reminder: Every 60 minutes

**Config file**: `%APPDATA%\WorkHealthManager\config.json`

Users can modify via the Settings dialog in the application.

### Network & Security

- **No internet required**: Application works 100% offline
- **No data transmission**: All data stored locally
- **No telemetry**: No usage data collected
- **Privacy**: User data never leaves their computer

### Startup Installation

**Startup folder location:**
```
%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup
```

**Shortcut target:**
```
[Application Path]\dist\WorkHealthManager\WorkHealthManager.exe
```

### Known Issues

1. **Windows Defender may flag** during initial build
   - This is a false positive (common with PyInstaller)
   - Add exclusion if needed

2. **First startup may be slow** (~3-5 seconds)
   - Subsequent starts are faster
   - Consider SSD for best performance

3. **Antivirus interference** during build
   - See `BUILD_AND_DEPLOY.md` for solutions

### Support Matrix

| Windows Version | Status | Notes |
|-----------------|--------|-------|
| Windows 11 | ✅ Tested | Recommended |
| Windows 10 | ✅ Compatible | Fully supported |
| Windows 8.1 | ⚠️ Not tested | May work |
| Windows 7 | ❌ Not supported | Python 3.13 limitation |

### Deployment Scenarios

#### Scenario 1: Personal Use
- Build locally
- Install to startup
- Use directly

#### Scenario 2: Small Team (< 10 users)
- Build once
- ZIP and share
- Users extract and run

#### Scenario 3: Organization
- Create installer with Inno Setup
- Deploy via Group Policy
- Centralize configuration

### Advanced: Silent Startup

For completely silent startup (no window flash):

Edit startup shortcut properties:
- Run: Minimized
- Or use `start_silent.vbs` approach (for source version)

### Automated Deployment

**Using PowerShell:**

```powershell
# Download and extract
Invoke-WebRequest -Uri "https://example.com/WorkHealthManager.zip" -OutFile "WHM.zip"
Expand-Archive -Path "WHM.zip" -DestinationPath "C:\Program Files\WorkHealthManager"

# Create startup shortcut
$WshShell = New-Object -ComObject WScript.Shell
$Shortcut = $WshShell.CreateShortcut("$env:APPDATA\Microsoft\Windows\Start Menu\Programs\Startup\WorkHealthManager.lnk")
$Shortcut.TargetPath = "C:\Program Files\WorkHealthManager\WorkHealthManager.exe"
$Shortcut.Save()
```

### Version Management

**Recommended versioning:**
- Include version number in folder name
- Example: `WorkHealthManager_v1.0.0`
- Update version in about dialog

**Track versions:**
- Tag releases in Git
- Keep changelog
- Document breaking changes

### Logging & Debugging

**Enable logging:**
1. Build with `console=True` in spec file
2. Check console output
3. Log file location (if implemented): `%APPDATA%\WorkHealthManager\app.log`

**Debug build:**
```bash
# Edit WorkHealthManager.spec
console=True
debug=True

# Rebuild
pyinstaller WorkHealthManager.spec
```

---

## Quick Reference Commands

### Build
```bash
build.bat
```

### Install to Startup
```bash
install_startup.bat
```

### Remove from Startup
```bash
uninstall_startup.bat
```

### Run Executable
```bash
dist\WorkHealthManager\WorkHealthManager.exe
```

### Open Data Folder
```bash
explorer %APPDATA%\WorkHealthManager
```

### Open Startup Folder
```bash
explorer shell:startup
```

---

## Update Procedure

**For end users:**
1. Exit the running application
2. Backup your data folder (`%APPDATA%\WorkHealthManager`)
3. Replace the `WorkHealthManager` folder with the new version
4. Start the application
5. Verify data is intact

**For developers:**
1. Pull latest code
2. Run `build.bat`
3. Test the new build
4. Distribute to users

---

## License & Distribution

- Built with Python 3.13 and PyQt5
- Uses PyInstaller for packaging
- Dependencies bundled in executable
- See LICENSE file for terms

---

## Contact & Support

For issues or questions:
1. Check `BUILD_AND_DEPLOY.md` for detailed troubleshooting
2. Review this guide
3. Check the project documentation
4. Report issues via your project's issue tracker

---

**Version**: 1.0
**Last Updated**: 2025
**Platform**: Windows 10/11
