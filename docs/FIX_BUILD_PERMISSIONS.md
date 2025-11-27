# Fix Build Permission Error - Step by Step Guide

## Problem

PyInstaller build fails with:
```
PermissionError: [Errno 13] Permission denied: 'D:\workspace\worklife\build\WorkHealthManager\WorkHealthManager.exe'
```

## Cause

Windows Defender or antivirus software is scanning and locking the .exe file while PyInstaller is trying to write to it.

## Solution - Choose One Method

---

## METHOD 1: Add Folder Exclusion in Windows Security (RECOMMENDED)

### Step 1: Open Windows Security

1. Press `Win + I` to open Settings
2. Click **Update & Security**
3. Click **Windows Security** in the left sidebar
4. Click **Virus & threat protection**

### Step 2: Add Exclusions

1. Scroll down and click **Manage settings** under "Virus & threat protection settings"
2. Scroll down to **Exclusions**
3. Click **Add or remove exclusions**
4. Click **Add an exclusion**
5. Select **Folder**

### Step 3: Add These Folders

Add exclusions for BOTH of these folders:

1. First folder: `D:\workspace\worklife\build`
   - Navigate to `D:\workspace\worklife`
   - Select the `build` folder
   - Click **Select Folder**

2. Second folder: `D:\workspace\worklife\dist`
   - Navigate to `D:\workspace\worklife`
   - Select the `dist` folder
   - Click **Select Folder**

### Step 4: Build the Executable

Now run the build:

```bash
build.bat
```

OR manually:

```bash
venv\Scripts\activate
pyinstaller WorkHealthManager.spec
```

### Step 5: Remove Exclusions (Optional, After Build)

Once build succeeds, you can remove the exclusions:

1. Go back to Windows Security → Exclusions
2. Remove the `build` and `dist` folder exclusions

---

## METHOD 2: Temporarily Disable Real-time Protection

⚠️ **WARNING**: Only do this temporarily and re-enable immediately after build!

### Step 1: Disable Protection

1. Open Windows Security
2. Go to **Virus & threat protection**
3. Click **Manage settings**
4. Turn **OFF** the "Real-time protection" toggle
5. Confirm the UAC prompt

### Step 2: Build Immediately

```bash
build.bat
```

### Step 3: Re-enable Protection (IMPORTANT!)

1. Go back to Windows Security
2. Turn **ON** the "Real-time protection" toggle

---

## METHOD 3: Run Command Prompt as Administrator

### Step 1: Open as Admin

1. Press `Win + X`
2. Click **Command Prompt (Admin)** or **Windows PowerShell (Admin)**
3. Click **Yes** on the UAC prompt

### Step 2: Navigate to Project

```bash
cd D:\workspace\worklife
```

### Step 3: Activate Virtual Environment

```bash
venv\Scripts\activate
```

### Step 4: Build

```bash
pyinstaller WorkHealthManager.spec
```

---

## METHOD 4: Change Output Location

If antivirus is too aggressive with the workspace folder:

### Step 1: Create a Different Build Location

```bash
mkdir C:\Temp\WHMBuild
```

### Step 2: Edit WorkHealthManager.spec

Open `WorkHealthManager.spec` and add at the very top (after imports):

```python
import os

# Custom build paths
base_path = os.path.abspath('.')
distpath = 'C:\\Temp\\WHMBuild\\dist'
workpath = 'C:\\Temp\\WHMBuild\\build'
```

Then modify the Analysis section to use these paths:

```python
a = Analysis(
    ['src/main.py'],
    pathex=[base_path],
    # ... rest of the configuration ...
)
```

And at the end, add parameters to the build commands.

### Step 3: Build

```bash
pyinstaller WorkHealthManager.spec --distpath C:\Temp\WHMBuild\dist --workpath C:\Temp\WHMBuild\build
```

### Step 4: Copy Results

After successful build:

```bash
xcopy /E /I C:\Temp\WHMBuild\dist\WorkHealthManager dist\WorkHealthManager
```

---

## Verification After Build

After successful build, verify:

### 1. Check Files Exist

```bash
dir dist\WorkHealthManager
```

You should see:
- `WorkHealthManager.exe`
- `_internal` folder with resources
- Various DLL files

### 2. Test the Executable

```bash
dist\WorkHealthManager\WorkHealthManager.exe
```

The application should start without errors.

### 3. Check Size

The `dist\WorkHealthManager` folder should be approximately **150-200 MB**.

---

## Still Having Issues?

### Check if Antivirus is Different

If you're using third-party antivirus (Norton, McAfee, Avast, etc.):

1. Open your antivirus software
2. Look for "Exclusions" or "Exceptions"
3. Add the `build` and `dist` folders
4. Try building again

### Check for File Locks

Sometimes files are locked by other processes:

```bash
# In PowerShell (as Admin)
Get-Process | Where-Object {$_.Path -like "*WorkHealthManager*"}
```

If any processes are found, close them:

```bash
taskkill /F /IM WorkHealthManager.exe
```

### Use Process Monitor (Advanced)

1. Download Process Monitor from Microsoft Sysinternals
2. Run it while building
3. Filter for `WorkHealthManager.exe`
4. See exactly which process is locking the file

---

## Quick Build Commands Reference

### Using build.bat
```bash
build.bat
```

### Manual build
```bash
venv\Scripts\activate
pyinstaller WorkHealthManager.spec
```

### Clean build
```bash
rmdir /s /q build dist
pyinstaller WorkHealthManager.spec
```

### Build with custom paths
```bash
pyinstaller WorkHealthManager.spec --distpath C:\Temp\dist --workpath C:\Temp\build
```

---

## Next Steps After Successful Build

1. ✅ Test the executable: `dist\WorkHealthManager\WorkHealthManager.exe`
2. ✅ Install to startup: `install_startup.bat`
3. ✅ Reboot and verify auto-start works
4. ✅ (Optional) Remove antivirus exclusions

---

## Summary

**Recommended Order to Try:**

1. **METHOD 1** (Folder Exclusion) - Safest and most reliable
2. **METHOD 3** (Run as Admin) - Quick alternative
3. **METHOD 2** (Disable Protection) - Only if others don't work
4. **METHOD 4** (Different Location) - Last resort

**Most users succeed with METHOD 1.**

Good luck! 🚀
