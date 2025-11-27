@echo off
REM Complete build script for Work Health Manager
REM Builds executable and creates Windows installer

echo ========================================
echo Work Health Manager - Complete Build
echo ========================================
echo.

REM Navigate to project root
cd /d "%~dp0\.."

echo Step 1: Building executable...
echo ----------------------------------------
call scripts\build.bat
if errorlevel 1 (
    echo.
    echo Build failed! Cannot create installer.
    pause
    exit /b 1
)

echo.
echo Step 2: Creating installer...
echo ----------------------------------------
call scripts\build_installer.bat
if errorlevel 1 (
    echo.
    echo Installer creation failed!
    pause
    exit /b 1
)

echo.
echo ========================================
echo Complete build finished successfully!
echo ========================================
echo.
echo Created files:
echo   - Executable: dist\WorkHealthManager\WorkHealthManager.exe
echo   - Installer:  installer\WorkHealthManager_Setup_1.0.0.exe
echo.
pause
