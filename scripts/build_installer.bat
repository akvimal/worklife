@echo off
REM Build script for Work Health Manager Installer
REM Creates a Windows installer using Inno Setup

echo ========================================
echo Work Health Manager - Installer Builder
echo ========================================
echo.

REM Navigate to project root
cd /d "%~dp0\.."

REM Check if dist folder exists with the built application
if not exist "dist\WorkHealthManager\WorkHealthManager.exe" (
    echo ERROR: Application not built yet!
    echo Please run build.bat first to create the executable.
    echo.
    pause
    exit /b 1
)

REM Check if Inno Setup is installed
set "ISCC="
if exist "%ProgramFiles(x86)%\Inno Setup 6\ISCC.exe" (
    set "ISCC=%ProgramFiles(x86)%\Inno Setup 6\ISCC.exe"
) else if exist "%ProgramFiles%\Inno Setup 6\ISCC.exe" (
    set "ISCC=%ProgramFiles%\Inno Setup 6\ISCC.exe"
) else if exist "%ProgramFiles(x86)%\Inno Setup 5\ISCC.exe" (
    set "ISCC=%ProgramFiles(x86)%\Inno Setup 5\ISCC.exe"
) else if exist "%ProgramFiles%\Inno Setup 5\ISCC.exe" (
    set "ISCC=%ProgramFiles%\Inno Setup 5\ISCC.exe"
)

if "%ISCC%"=="" (
    echo ERROR: Inno Setup not found!
    echo.
    echo Please install Inno Setup from:
    echo https://jrsoftware.org/isdl.php
    echo.
    echo After installation, run this script again.
    echo.
    pause
    exit /b 1
)

echo Found Inno Setup: %ISCC%
echo.

REM Create installer output directory
if not exist "installer" mkdir installer

echo Building installer...
echo.

"%ISCC%" "scripts\installer.iss"

if errorlevel 1 (
    echo.
    echo ERROR: Installer build failed!
    echo Check the error messages above.
    pause
    exit /b 1
)

echo.
echo ========================================
echo Installer built successfully!
echo ========================================
echo.
echo Installer location: installer\WorkHealthManager_Setup_1.0.0.exe
echo.
echo You can distribute this installer to users.
echo.
pause
