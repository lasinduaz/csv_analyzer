@echo off
REM Setup script for CSV Analyzer (Windows)
REM Run with: setup.bat

echo ======================================
echo   CSV Analyzer Setup
echo ======================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo X Python is not installed!
    echo Please install Python 3.8 or higher from https://www.python.org/
    pause
    exit /b 1
)

echo + Python found
python --version
echo.

REM Check if pip is installed
pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo X pip is not installed!
    echo Please install pip
    pause
    exit /b 1
)

echo + pip found
pip --version
echo.

REM Create virtual environment (optional)
set /p create_venv="Create virtual environment? (recommended) [y/n]: "

if /i "%create_venv%"=="y" (
    echo Creating virtual environment...
    python -m venv venv
    
    echo Activating virtual environment...
    call venv\Scripts\activate.bat
    
    echo + Virtual environment created and activated
    echo.
)

REM Install dependencies
echo Installing dependencies...
pip install -r requirement.txt

if %errorlevel% neq 0 (
    echo X Failed to install dependencies
    pause
    exit /b 1
)

echo + Dependencies installed successfully!
echo.

REM Create necessary directories
echo Creating output directories...
if not exist logs mkdir logs
if not exist exports mkdir exports
if not exist visualizations mkdir visualizations

echo + Directories created
echo.

REM Run tests
set /p run_tests="Run tests? [y/n]: "

if /i "%run_tests%"=="y" (
    echo Running tests...
    pytest test_analyzer.py -v
    echo.
)

echo ======================================
echo   Setup Complete!
echo ======================================
echo.
echo To get started:
echo.
echo   1. Interactive mode:
echo      python menu.py
echo.
echo   2. Simple mode:
echo      python main.py
echo.
echo   3. Quick start guide:
echo      See QUICKSTART.md
echo.
echo   4. Full documentation:
echo      See README.md
echo.

if /i "%create_venv%"=="y" (
    echo Note: To activate virtual environment next time, run:
    echo       venv\Scripts\activate.bat
    echo.
)

echo Happy analyzing! [chart emoji]
echo.
pause
