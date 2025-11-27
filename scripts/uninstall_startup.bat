@echo off
REM Uninstall Work Health Manager from Windows Startup
REM This script removes the application from auto-start

echo ========================================
echo Work Health Manager - Remove from Startup
echo ========================================
echo.

REM Get the Windows Startup folder
set "STARTUP_FOLDER=%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup"
set "SHORTCUT_PATH=%STARTUP_FOLDER%\WorkHealthManager.lnk"

echo Startup folder: %STARTUP_FOLDER%
echo.

REM Check if shortcut exists
if not exist "%SHORTCUT_PATH%" (
    echo Work Health Manager is not installed in startup.
    echo Nothing to remove.
    echo.
    pause
    exit /b 0
)

REM Ask for confirmation
echo This will remove Work Health Manager from Windows startup.
echo The application will no longer start automatically when you log in.
echo.
choice /C YN /M "Do you want to continue"
if errorlevel 2 goto :cancel
if errorlevel 1 goto :uninstall

:uninstall
echo.
echo Removing startup shortcut...

del "%SHORTCUT_PATH%"

if not exist "%SHORTCUT_PATH%" (
    echo.
    echo ========================================
    echo SUCCESS! Removed from startup
    echo ========================================
    echo.
    echo Work Health Manager will no longer start automatically.
    echo You can still run it manually from the installed location.
    echo.
    echo To reinstall startup, run: scripts\install_startup.bat
    echo.
) else (
    echo.
    echo ERROR: Failed to remove shortcut
    echo Please try running as Administrator
    echo Or manually delete: %SHORTCUT_PATH%
    echo.
)

pause
exit /b 0

:cancel
echo.
echo Uninstall cancelled.
echo.
pause
exit /b 0
