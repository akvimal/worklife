@echo off
REM Build script for Work Health Manager
REM Creates a standalone Windows executable

echo ========================================
echo Work Health Manager - Build Script
echo ========================================
echo.

REM Navigate to project root
cd /d "%~dp0\.."

REM Check if virtual environment exists
if not exist "venv\Scripts\activate.bat" (
    echo ERROR: Virtual environment not found
    echo Please create it first: python -m venv venv
    pause
    exit /b 1
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment
    pause
    exit /b 1
)

echo Checking PyInstaller installation...
pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo PyInstaller not found. Installing...
    pip install pyinstaller
    if errorlevel 1 (
        echo ERROR: Failed to install PyInstaller
        pause
        exit /b 1
    )
)

echo.
echo Cleaning previous builds...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist

echo.
echo Building executable...
echo This may take a few minutes...
echo.

REM Run PyInstaller with spec file from scripts folder
pyinstaller scripts\WorkHealthManager.spec --distpath dist --workpath build

if errorlevel 1 (
    echo.
    echo ERROR: Build failed!
    echo Check the error messages above.
    pause
    exit /b 1
)

echo.
echo ========================================
echo Build completed successfully!
echo ========================================
echo.
echo Executable location: dist\WorkHealthManager\WorkHealthManager.exe
echo.
echo Next steps:
echo 1. Test: dist\WorkHealthManager\WorkHealthManager.exe
echo 2. Create installer: scripts\build_installer.bat
echo.
pause
