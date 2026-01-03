@echo off
echo ===============================================
echo ICT Lab Usage Report Generator
echo ===============================================
echo.
echo Checking Python installation...
python --version
echo.
echo Installing dependencies...
pip install -r requirements.txt
echo.
echo Generating reports...
python generate_report.py
echo.
echo ===============================================
echo Report generation complete!
echo Check the 'output' folder for your reports.
echo ===============================================
pause
