# Windows Executable & Startup Setup - README

## Overview

Your Work Health Manager application is now ready to be built as a standalone Windows executable with automatic startup functionality.

## What's Been Set Up

### 1. Build Configuration ✅

**Files created:**
- `WorkHealthManager.spec` - PyInstaller configuration for building the executable
- `build.bat` - Automated build script for easy executable creation

**Features:**
- Optimized for Windows
- Bundles all dependencies (no Python required)
- Includes resources (themes, styles)
- Creates onedir distribution (faster startup)

### 2. Startup Installation Scripts ✅

**Files created:**
- `install_startup.bat` - Automatically adds app to Windows Startup
- `uninstall_startup.bat` - Removes app from Windows Startup

**What they do:**
- Create shortcut in Windows Startup folder
- Configure silent background start
- Work with the built executable

### 3. Documentation ✅

**Files created:**
- `BUILD_AND_DEPLOY.md` - Complete build and deployment guide (technical)
- `EXECUTABLE_GUIDE.md` - User and developer quick reference

---

## Next Steps - Building the Executable

### Option 1: Try Building Now

**Important**: There's a known issue with Windows Defender/antivirus blocking PyInstaller during the build process.

To build:
```bash
build.bat
```

If you get a "Permission Denied" error, see Option 2 below.

### Option 2: Build with Antivirus Exclusion (Recommended)

The build process is being blocked by Windows security. Here's how to resolve it:

#### Method A: Add Folder Exclusion (Recommended)

1. Open **Windows Security**
   - Press `Win + I` → Update & Security → Windows Security
   - Click "Virus & threat protection"

2. Add exclusion
   - Click "Manage settings"
   - Scroll to "Exclusions"
   - Click "Add or remove exclusions"
   - Click "Add an exclusion" → "Folder"
   - Select: `D:\workspace\worklife\dist`
   - Also add: `D:\workspace\worklife\build`

3. Build the executable
   ```bash
   build.bat
   ```

4. Remove exclusions (optional, after build succeeds)

#### Method B: Temporarily Disable Real-time Protection

⚠️ **Only while building, re-enable immediately after**

1. Windows Security → Virus & threat protection
2. Manage settings
3. Turn off "Real-time protection" temporarily
4. Run `build.bat`
5. **Turn protection back on**

#### Method C: Run as Administrator

1. Right-click "Command Prompt"
2. Select "Run as administrator"
3. Navigate to project:
   ```bash
   cd D:\workspace\worklife
   ```
4. Activate venv:
   ```bash
   venv\Scripts\activate
   ```
5. Build:
   ```bash
   pyinstaller WorkHealthManager.spec
   ```

### Option 3: Alternative Build Location

If all else fails, build in a different location:

1. Edit `WorkHealthManager.spec`
2. Change output paths at the top:
   ```python
   distpath = 'C:\\Temp\\WorkHealth\\dist'
   workpath = 'C:\\Temp\\WorkHealth\\build'
   ```
3. Add these parameters to Analysis, PYZ, and COLLECT
4. Run `pyinstaller WorkHealthManager.spec`

---

## After Successful Build

### 1. Test the Executable

```bash
# Run the built executable
dist\WorkHealthManager\WorkHealthManager.exe
```

**Verify:**
- [ ] Application starts without errors
- [ ] All tabs are functional
- [ ] Database created in `%APPDATA%\WorkHealthManager\`
- [ ] Settings work
- [ ] Timer functions
- [ ] Notifications appear
- [ ] Both themes work

### 2. Install to Startup (Optional)

```bash
# Add to Windows Startup
install_startup.bat
```

**Test:**
- Reboot your computer
- Verify app starts automatically
- Check system tray for icon

### 3. Distribution

**To share with others:**
1. ZIP the entire `dist\WorkHealthManager\` folder
2. Send to users
3. Users extract and run `WorkHealthManager.exe`
4. (Optional) Users can run `install_startup.bat` from the extracted folder

---

## Build Output Structure

After successful build:

```
dist/
└── WorkHealthManager/
    ├── WorkHealthManager.exe          ← Main executable
    ├── _internal/                     ← Dependencies (DO NOT DELETE)
    │   ├── PyQt5/
    │   ├── resources/
    │   │   └── styles/
    │   │       ├── light.qss
    │   │       └── dark.qss
    │   └── [many DLL files]
    └── [Python runtime files]
```

**Important**: The entire `WorkHealthManager` folder must be kept together. Don't move just the .exe file.

---

## Troubleshooting

### Build fails with "Permission Denied"

→ See "Option 2" above (antivirus exclusion)

### "ModuleNotFoundError" during build

1. Ensure virtual environment is activated
2. Reinstall dependencies:
   ```bash
   pip install -r requirements.txt --force-reinstall
   ```
3. Rebuild

### Executable won't start

1. Check if antivirus is blocking it
2. Right-click exe → Properties → Unblock
3. Try running as administrator

### Missing themes in executable

1. Check `WorkHealthManager.spec` includes resources:
   ```python
   datas = [
       ('resources/styles/*.qss', 'resources/styles'),
   ],
   ```
2. Rebuild

### Build takes too long

This is normal. First build: 3-5 minutes. Subsequent builds: 1-2 minutes.

---

## File Reference

| File | Purpose | When to Use |
|------|---------|-------------|
| `WorkHealthManager.spec` | Build configuration | Customize build settings |
| `build.bat` | Automated build script | Building the executable |
| `install_startup.bat` | Install to startup | Enable auto-start |
| `uninstall_startup.bat` | Remove from startup | Disable auto-start |
| `BUILD_AND_DEPLOY.md` | Technical guide | Detailed instructions |
| `EXECUTABLE_GUIDE.md` | Quick reference | End-user guide |

---

## Quick Command Reference

```bash
# Build executable
build.bat

# Manual build
venv\Scripts\activate
pyinstaller WorkHealthManager.spec

# Clean and rebuild
rmdir /s /q build dist
pyinstaller WorkHealthManager.spec

# Test executable
dist\WorkHealthManager\WorkHealthManager.exe

# Install to startup
install_startup.bat

# Remove from startup
uninstall_startup.bat

# Open app data folder
explorer %APPDATA%\WorkHealthManager

# Open startup folder
explorer shell:startup
```

---

## Current Status

✅ **Completed:**
- PyInstaller spec file created
- Build script created
- Startup installation scripts created
- Comprehensive documentation created

⏳ **Pending:**
- Build executable (blocked by antivirus - see solutions above)
- Test executable
- Install to startup

---

## Getting Help

1. **Build issues**: See `BUILD_AND_DEPLOY.md` → Troubleshooting section
2. **Usage questions**: See `EXECUTABLE_GUIDE.md`
3. **Development**: See `.claude/` documentation files

---

## What's Different from Source Version

| Aspect | Source (Python) | Executable |
|--------|-----------------|------------|
| **Startup** | `python src/main.py` | Double-click .exe |
| **Requirements** | Python + packages | None (standalone) |
| **Distribution** | Share source code | Share dist folder |
| **Size** | ~10 MB | ~200 MB |
| **Startup time** | 2-3 seconds | 3-5 seconds |
| **Portability** | Requires setup | Copy and run |

---

## Next Steps Summary

1. **Choose a method** from Option 1, 2, or 3 above
2. **Build the executable** using `build.bat`
3. **Test thoroughly** - run the exe, check all features
4. **Install to startup** (optional) - run `install_startup.bat`
5. **Distribute** (if sharing) - ZIP the `dist\WorkHealthManager\` folder

---

## Important Notes

- **Keep folder structure intact**: The .exe needs the `_internal` folder
- **Antivirus may flag it**: This is normal with PyInstaller (false positive)
- **First run creates database**: In `%APPDATA%\WorkHealthManager\`
- **User data is preserved**: Stored separately from the application
- **Multiple installs**: Possible, but only one should be in startup

---

## Support

For detailed technical information, see:
- `BUILD_AND_DEPLOY.md` - Complete build and deployment guide
- `EXECUTABLE_GUIDE.md` - Quick reference for users and developers

Good luck with your build! 🚀
