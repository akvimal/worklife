# Build and Deploy Guide

Complete guide for building a Windows executable and setting up automatic startup for Work Health Manager.

## Quick Start

```bash
# 1. Build the executable
build.bat

# 2. Test the executable
dist\WorkHealthManager\WorkHealthManager.exe

# 3. Install to startup (optional)
install_startup.bat
```

## Table of Contents

- [Building the Executable](#building-the-executable)
- [Troubleshooting Build Issues](#troubleshooting-build-issues)
- [Installing to Startup](#installing-to-startup)
- [Distribution](#distribution)
- [Advanced Configuration](#advanced-configuration)

---

## Building the Executable

### Prerequisites

1. **Virtual Environment**: Ensure venv is set up
   ```bash
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **PyInstaller**: Should be installed via requirements.txt
   ```bash
   pip show pyinstaller
   ```

### Build Methods

#### Method 1: Using build.bat (Recommended)

Simply double-click `build.bat` or run from command line:

```bash
build.bat
```

This script will:
- Activate the virtual environment
- Check PyInstaller installation
- Clean previous builds
- Build the executable
- Show success message

#### Method 2: Manual Build

```bash
# Activate virtual environment
venv\Scripts\activate

# Clean previous builds
rmdir /s /q build dist

# Build using spec file
pyinstaller WorkHealthManager.spec
```

### Build Output

After successful build:

```
dist/
└── WorkHealthManager/
    ├── WorkHealthManager.exe    ← Main executable
    ├── resources/
    │   └── styles/
    │       ├── light.qss
    │       └── dark.qss
    └── [various DLL and dependency files]
```

**Executable location**: `dist\WorkHealthManager\WorkHealthManager.exe`

**Build time**: 2-5 minutes (depending on system)

**Size**: ~150-200 MB (includes Python runtime and all dependencies)

---

## Troubleshooting Build Issues

### Issue 1: Permission Denied Error

**Symptom:**
```
PermissionError: [Errno 13] Permission denied: 'D:\workspace\worklife\dist\WorkHealthManager.exe'
```

**Causes:**
1. Windows Defender / Antivirus scanning the file
2. Previous executable still running
3. File locked by another process

**Solutions:**

#### Solution A: Temporary Antivirus Exclusion (Recommended)

1. Open Windows Security
2. Go to "Virus & threat protection"
3. Click "Manage settings"
4. Scroll to "Exclusions"
5. Add folder exclusion for: `D:\workspace\worklife\dist`
6. Try building again
7. Remove exclusion after build completes

#### Solution B: Close Running Processes

```bash
# Check for running instances
tasklist | findstr WorkHealthManager

# If found, kill the process
taskkill /F /IM WorkHealthManager.exe
```

#### Solution C: Run as Administrator

1. Right-click Command Prompt
2. Select "Run as Administrator"
3. Navigate to project folder
4. Run `build.bat`

#### Solution D: Manual Retry

Sometimes Windows Defender releases the lock after a moment:

```bash
# Wait 30 seconds
timeout /t 30

# Try again
pyinstaller WorkHealthManager.spec
```

#### Solution E: Build in Different Location

```bash
# Change output directory in WorkHealthManager.spec
# Add before Analysis:
distpath = 'C:\\Temp\\WorkHealth\\dist'
buildpath = 'C:\\Temp\\WorkHealth\\build'

# Then modify Analysis, PYZ, EXE accordingly
```

### Issue 2: Missing Modules

**Symptom:**
```
ModuleNotFoundError: No module named 'xyz'
```

**Solution:**

Edit `WorkHealthManager.spec` and add to `hiddenimports`:

```python
hiddenimports = [
    'plyer.platforms.win.notification',
    'peewee',
    'schedule',
    'darkdetect',
    'xyz',  # Add missing module here
],
```

### Issue 3: Missing Resources

**Symptom:**
- Application runs but themes don't load
- Missing styles or resources

**Solution:**

Check that resources are included in `WorkHealthManager.spec`:

```python
datas = [
    ('resources/styles/*.qss', 'resources/styles'),
    # Add other resources here
],
```

### Issue 4: Build Size Too Large

**Current size**: ~150-200 MB

**To reduce (optional)**:

1. Use UPX compression (already enabled in spec)
2. Exclude unnecessary libraries in spec:

```python
excludes=[
    'matplotlib',
    'numpy',
    'pandas',
    'scipy',
    'PIL',
    'tkinter',
    'test',
    'unittest',
],
```

---

## Installing to Startup

### Automatic Installation

Run `install_startup.bat`:

```bash
install_startup.bat
```

This will:
1. Check if executable exists
2. Create a shortcut in Windows Startup folder
3. Configure it to run silently on login

**Startup folder location**:
```
%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup
```

### Manual Installation

1. Navigate to: `dist\WorkHealthManager\`
2. Right-click `WorkHealthManager.exe`
3. Select "Create shortcut"
4. Press `Win + R` and type: `shell:startup`
5. Move the shortcut to the Startup folder

### Removing from Startup

Run `uninstall_startup.bat`:

```bash
uninstall_startup.bat
```

Or manually delete:
```
%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup\WorkHealthManager.lnk
```

---

## Distribution

### Distributing to Other Computers

The `dist\WorkHealthManager\` folder contains everything needed to run on another Windows PC.

#### Option 1: Folder Distribution

1. Compress the entire `dist\WorkHealthManager\` folder to ZIP
2. Send to recipient
3. Recipient extracts and runs `WorkHealthManager.exe`

#### Option 2: Installer Creation (Advanced)

Use tools like:
- **Inno Setup** (free): Create professional Windows installer
- **NSIS** (free): Nullsoft Scriptable Install System
- **Advanced Installer** (commercial): Feature-rich installer

#### Option 3: Single File Executable

To create a single .exe file (larger but simpler):

1. Edit `WorkHealthManager.spec`:

```python
# Change from onedir to onefile
exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name=app_name,
    # ... other settings ...
)

# Remove COLLECT section
```

2. Rebuild: `pyinstaller WorkHealthManager.spec`

**Note**: Single file is slower to start (extracts to temp each time)

### System Requirements

**Minimum:**
- Windows 10 or later
- 100 MB disk space
- No Python installation required (standalone)

**Recommended:**
- Windows 11
- 200 MB disk space
- Solid State Drive for faster startup

---

## Advanced Configuration

### Custom Icon

1. Create or download an `.ico` file
2. Save to: `resources/icons/app_icon.ico`
3. Edit `WorkHealthManager.spec`:

```python
exe = EXE(
    # ... other parameters ...
    icon='resources/icons/app_icon.ico',  # Uncomment this line
)
```

4. Rebuild

### Build Optimization

#### Faster Builds (Development)

```bash
# Skip UPX compression (faster build, larger file)
pyinstaller WorkHealthManager.spec --noupx
```

#### Smaller Builds (Production)

1. Enable all exclusions in spec file
2. Use UPX compression (already enabled)
3. Remove unused code/imports
4. Consider using onefile mode

### Debug Build

To troubleshoot issues:

1. Edit `WorkHealthManager.spec`:

```python
exe = EXE(
    # ... other parameters ...
    console=True,  # Show console window
    debug=True,    # Enable debug output
)
```

2. Rebuild and check console output

### Multiple Python Versions

If you have multiple Python installations:

```bash
# Use specific Python version
C:\Python311\python.exe -m PyInstaller WorkHealthManager.spec
```

---

## Testing the Executable

### Basic Test

1. Close any running instances
2. Run: `dist\WorkHealthManager\WorkHealthManager.exe`
3. Verify:
   - [ ] Application window appears
   - [ ] All tabs are visible
   - [ ] Database created in `%APPDATA%\WorkHealthManager\`
   - [ ] Settings can be changed
   - [ ] Timer works
   - [ ] Notifications appear
   - [ ] Theme switches work

### Startup Test

1. Install to startup: `install_startup.bat`
2. Reboot computer
3. Verify application starts automatically
4. Check system tray for icon

### Distribution Test

1. Copy `dist\WorkHealthManager\` to USB drive
2. Test on different Windows PC
3. Verify it runs without issues
4. Check for missing dependencies

---

## Build Automation

### Automated Build Script

For regular builds, create `auto_build.bat`:

```batch
@echo off
set BUILD_DATE=%DATE:~-4,4%%DATE:~-10,2%%DATE:~-7,2%
set BUILD_TIME=%TIME:~0,2%%TIME:~3,2%

echo Building version %BUILD_DATE%_%BUILD_TIME%...

call venv\Scripts\activate
rmdir /s /q build dist
pyinstaller WorkHealthManager.spec

if errorlevel 0 (
    ren dist\WorkHealthManager dist\WorkHealthManager_%BUILD_DATE%_%BUILD_TIME%
    echo Build complete: WorkHealthManager_%BUILD_DATE%_%BUILD_TIME%
)
```

### CI/CD Integration

For GitHub Actions / GitLab CI:

```yaml
# .github/workflows/build.yml
name: Build Executable

on: [push]

jobs:
  build:
    runs-on: windows-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
        with:
          python-version: '3.11'
      - run: pip install -r requirements.txt
      - run: pyinstaller WorkHealthManager.spec
      - uses: actions/upload-artifact@v2
        with:
          name: WorkHealthManager
          path: dist/WorkHealthManager/
```

---

## Common Questions

### Q: Do users need Python installed?
**A:** No, the executable includes everything needed.

### Q: Will it work on Windows 7/8?
**A:** Possibly, but not tested. Windows 10+ recommended.

### Q: Can I rename the executable?
**A:** Yes, but maintain the folder structure.

### Q: How do I update the application?
**A:** Rebuild and replace the `dist\WorkHealthManager\` folder.

### Q: Can I install multiple versions?
**A:** Yes, each in a different folder. Only one should be in startup.

### Q: How do I uninstall?
**A:**
1. Remove from startup: `uninstall_startup.bat`
2. Delete the `dist\WorkHealthManager\` folder
3. (Optional) Delete `%APPDATA%\WorkHealthManager\` for data

---

## Support

For issues:
1. Check this guide first
2. Try the troubleshooting steps
3. Check the console output (debug build)
4. Review the PyInstaller warnings in `build\WorkHealthManager\warn-WorkHealthManager.txt`

---

## Next Steps

After successful build:

1. ✅ Test the executable thoroughly
2. ✅ Install to startup if desired
3. ✅ Create backups of the build
4. ✅ Distribute to other computers
5. ✅ Create custom icon (optional)
6. ✅ Set up automated builds (optional)

**Congratulations!** You now have a standalone Windows application that runs independently of Python.
