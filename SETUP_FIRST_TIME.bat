@echo off
REM ============================================================
REM ICT Report Generator - First Time Setup
REM Run this ONCE after extracting the package
REM Location: D:\ICT\ict_report_generator
REM ============================================================

title ICT Report Generator - First Time Setup

color 0A
echo.
echo ============================================================
echo     ICT LAB USAGE REPORT GENERATOR - FIRST TIME SETUP
echo ============================================================
echo.
echo This will:
echo   1. Check Python installation
echo   2. Install all required dependencies
echo   3. Create necessary folders
echo   4. Test the setup
echo.
echo Press any key to continue...
pause >nul
cls

echo.
echo ============================================================
echo [STEP 1/5] Checking Python Installation
echo ============================================================
echo.

python --version
if errorlevel 1 (
    color 0C
    echo.
    echo [ERROR] Python is NOT installed!
    echo.
    echo Please install Python:
    echo   1. Go to: https://www.python.org/downloads/
    echo   2. Download latest Python
    echo   3. During installation, CHECK: "Add Python to PATH"
    echo   4. After installation, run this script again
    echo.
    pause
    exit /b 1
)

echo.
echo Python is installed! ✓
timeout /t 2 >nul

cls
echo.
echo ============================================================
echo [STEP 2/5] Creating Folders
echo ============================================================
echo.

if not exist "input" (
    mkdir input
    echo Created: input\ folder ✓
) else (
    echo input\ folder already exists ✓
)

if not exist "output" (
    mkdir output
    echo Created: output\ folder ✓
) else (
    echo output\ folder already exists ✓
)

echo.
timeout /t 2 >nul

cls
echo.
echo ============================================================
echo [STEP 3/5] Installing Dependencies
echo ============================================================
echo.
echo This may take 1-2 minutes...
echo.

pip install -r requirements.txt

if errorlevel 1 (
    color 0C
    echo.
    echo [ERROR] Failed to install dependencies!
    echo.
    echo Try running CMD as Administrator and run this script again.
    echo.
    pause
    exit /b 1
)

echo.
echo Dependencies installed successfully! ✓
timeout /t 2 >nul

cls
echo.
echo ============================================================
echo [STEP 4/5] Verifying Installation
echo ============================================================
echo.

echo Checking pandas...
pip show pandas >nul 2>&1
if errorlevel 1 (
    echo [FAILED] pandas ✗
    set FAILED=1
) else (
    echo [OK] pandas ✓
)

echo Checking openpyxl...
pip show openpyxl >nul 2>&1
if errorlevel 1 (
    echo [FAILED] openpyxl ✗
    set FAILED=1
) else (
    echo [OK] openpyxl ✓
)

echo Checking matplotlib...
pip show matplotlib >nul 2>&1
if errorlevel 1 (
    echo [FAILED] matplotlib ✗
    set FAILED=1
) else (
    echo [OK] matplotlib ✓
)

echo Checking seaborn...
pip show seaborn >nul 2>&1
if errorlevel 1 (
    echo [FAILED] seaborn ✗
    set FAILED=1
) else (
    echo [OK] seaborn ✓
)

if defined FAILED (
    color 0C
    echo.
    echo [ERROR] Some dependencies failed to install!
    echo Please check the errors above and try again.
    echo.
    pause
    exit /b 1
)

echo.
echo All dependencies verified! ✓
timeout /t 2 >nul

cls
echo.
echo ============================================================
echo [STEP 5/5] Setup Summary
echo ============================================================
echo.

echo Location:      D:\ICT\ict_report_generator
echo Python:        Installed ✓
echo Dependencies:  Installed ✓
echo Folders:       Created ✓
echo.
echo ============================================================
echo.
color 0A
echo         ✓ SETUP COMPLETE! ✓
echo.
echo ============================================================
echo.
echo NEXT STEPS:
echo.
echo 1. Copy your Excel file to: input\ folder
echo    Example: exported_Data31-12-2025-03_29_16.xlsx
echo.
echo 2. Run the report generator:
echo    - Double-click: RUN_D_DRIVE.bat
echo    OR
echo    - Command: python generate_report.py
echo.
echo 3. Get your reports from: output\ folder
echo.
echo ============================================================
echo.
echo Opening 'input' folder...
echo Place your Excel file here!
echo.
timeout /t 3 >nul
start input

echo.
echo Press any key to exit setup...
pause >nul
