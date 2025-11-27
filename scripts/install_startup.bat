@echo off
REM Install Work Health Manager to Windows Startup
REM This script adds the application to run automatically when Windows starts

echo ========================================
echo Work Health Manager - Startup Installer
echo ========================================
echo.

REM Navigate to project root
cd /d "%~dp0\.."

REM Check if executable exists
if not exist "dist\WorkHealthManager\WorkHealthManager.exe" (
    echo ERROR: Executable not found!
    echo Please build the application first using scripts\build.bat
    echo.
    pause
    exit /b 1
)

REM Get the full path to the executable
set "EXE_PATH=%CD%\dist\WorkHealthManager\WorkHealthManager.exe"

REM Get the Windows Startup folder
set "STARTUP_FOLDER=%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup"

echo Executable path: %EXE_PATH%
echo Startup folder: %STARTUP_FOLDER%
echo.

REM Ask for confirmation
echo This will create a shortcut in your Startup folder so that
echo Work Health Manager runs automatically when you log in to Windows.
echo.
choice /C YN /M "Do you want to continue"
if errorlevel 2 goto :cancel
if errorlevel 1 goto :install

:install
echo.
echo Creating startup shortcut...

REM Create a VBScript to create the shortcut (because batch can't create shortcuts directly)
echo Set oWS = WScript.CreateObject("WScript.Shell") > "%TEMP%\CreateShortcut.vbs"
echo sLinkFile = "%STARTUP_FOLDER%\WorkHealthManager.lnk" >> "%TEMP%\CreateShortcut.vbs"
echo Set oLink = oWS.CreateShortcut(sLinkFile) >> "%TEMP%\CreateShortcut.vbs"
echo oLink.TargetPath = "%EXE_PATH%" >> "%TEMP%\CreateShortcut.vbs"
echo oLink.WorkingDirectory = "%CD%\dist\WorkHealthManager" >> "%TEMP%\CreateShortcut.vbs"
echo oLink.Description = "Work Health Manager - Health and Productivity Tracker" >> "%TEMP%\CreateShortcut.vbs"
echo oLink.WindowStyle = 1 >> "%TEMP%\CreateShortcut.vbs"
echo oLink.Save >> "%TEMP%\CreateShortcut.vbs"

REM Run the VBScript
cscript //nologo "%TEMP%\CreateShortcut.vbs"

REM Clean up
del "%TEMP%\CreateShortcut.vbs"

if exist "%STARTUP_FOLDER%\WorkHealthManager.lnk" (
    echo.
    echo ========================================
    echo SUCCESS! Startup installed successfully
    echo ========================================
    echo.
    echo Work Health Manager will now start automatically
    echo when you log in to Windows.
    echo.
    echo To remove from startup, run: scripts\uninstall_startup.bat
    echo Or manually delete: %STARTUP_FOLDER%\WorkHealthManager.lnk
    echo.
) else (
    echo.
    echo ERROR: Failed to create shortcut
    echo Please try running as Administrator
    echo.
)

pause
exit /b 0

:cancel
echo.
echo Installation cancelled.
echo.
pause
exit /b 0
