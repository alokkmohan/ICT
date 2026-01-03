@echo off
REM ============================================================
REM ICT Lab Usage Report Generator
REM Location: D:\ICT\ict_report_generator
REM ============================================================

title ICT Report Generator

echo.
echo ============================================================
echo          ICT LAB USAGE REPORT GENERATOR
echo ============================================================
echo.

REM Check if we're in the right directory
if not exist "generate_report.py" (
    echo [ERROR] generate_report.py not found!
    echo Please run this from D:\ICT\ict_report_generator
    echo.
    pause
    exit /b 1
)

echo [1/4] Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found!
    echo Please install Python from https://python.org/downloads/
    echo Remember to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)
echo       Python found! ✓
echo.

echo [2/4] Checking dependencies...
pip show pandas >nul 2>&1
if errorlevel 1 (
    echo       Installing dependencies...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo [ERROR] Failed to install dependencies
        pause
        exit /b 1
    )
) else (
    echo       Dependencies already installed ✓
)
echo.

echo [3/4] Checking for Excel files in 'input' folder...
if not exist "input\*.xlsx" if not exist "input\*.xls" (
    echo [WARNING] No Excel files found in 'input' folder!
    echo Please copy your Excel file to: D:\ICT\ict_report_generator\input\
    echo File can have any name (e.g., exported_Data31-12-2025-03_29_16.xlsx)
    echo.
    pause
    exit /b 1
)
echo       Excel file(s) found ✓
echo.

echo [4/4] Generating reports...
echo ============================================================
echo.

python generate_report.py

echo.
echo ============================================================
echo.

if errorlevel 1 (
    echo [ERROR] Report generation failed!
    echo Please check the error messages above.
) else (
    echo [SUCCESS] Reports generated successfully! ✓
    echo.
    echo Reports saved in: D:\ICT\ict_report_generator\output\
    echo.
    echo Opening output folder...
    start output
)

echo.
echo ============================================================
echo Press any key to exit...
pause >nul
