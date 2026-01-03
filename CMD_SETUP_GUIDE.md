# ICT Report Generator - CMD Setup Guide for D:\ICT

## 📂 Step-by-Step Setup Instructions

### STEP 1: Extract Package
```cmd
1. Download: ict_report_generator_v2.tar.gz
2. Extract to: D:\ICT\ict_report_generator
```

Your folder structure should look like:
```
D:\ICT\
  └── ict_report_generator\
      ├── input\
      ├── output\
      ├── generate_report.py
      ├── requirements.txt
      ├── run_windows.bat
      └── README.md
```

---

### STEP 2: Install Python (If Not Installed)

1. Check if Python is installed:
```cmd
python --version
```

If you see version number (like `Python 3.11.0`), skip to STEP 3.

If not installed:
- Download from: https://www.python.org/downloads/
- **IMPORTANT**: During installation, check ✅ "Add Python to PATH"

---

### STEP 3: Open Command Prompt in D:\ICT

**Method 1 (Easy):**
1. Open File Explorer
2. Navigate to `D:\ICT\ict_report_generator`
3. Type `cmd` in address bar and press Enter

**Method 2:**
1. Press `Win + R`
2. Type: `cmd`
3. In CMD, type:
```cmd
D:
cd D:\ICT\ict_report_generator
```

---

### STEP 4: Install Dependencies

In Command Prompt, run:
```cmd
pip install -r requirements.txt
```

You should see:
```
Collecting pandas==2.1.4
Collecting openpyxl==3.1.2
...
Successfully installed pandas-2.1.4 openpyxl-3.1.2 ...
```

**If you get error "pip not found":**
```cmd
python -m pip install -r requirements.txt
```

---

### STEP 5: Add Your Excel File

Copy your Excel file to the `input` folder:
```
D:\ICT\ict_report_generator\input\
  └── exported_Data31-12-2025-03_29_16.xlsx  👈 Your file here
```

**File can have ANY name!**

---

### STEP 6: Run the Script

**Option A - Double-click (Easiest):**
```
Double-click: run_windows.bat
```

**Option B - Command Line:**
```cmd
python generate_report.py
```

---

### STEP 7: Get Your Reports

Check the `output` folder:
```
D:\ICT\ict_report_generator\output\
  ├── ICT_Report_20251231_120000.xlsx      👈 Your Excel report
  └── ICT_Dashboard_20251231_120000.png    👈 Your dashboard
```

---

## 🎯 Complete Example Run

Here's what you'll see in CMD:

```cmd
D:\ICT\ict_report_generator>python generate_report.py

================================================================================
ICT LAB USAGE REPORT GENERATOR - Enhanced Version
Handles any Excel filename pattern (e.g., exported_Data31-12-2025-03_29_16.xlsx)
================================================================================

📂 Found Excel file: exported_Data31-12-2025-03_29_16.xlsx
📅 Detected data date from filename: 31-Dec-2025
✓ Data loaded successfully!
  Total Schools: 758
  Total Districts: 77

================================================================================
ICT LAB USAGE SUMMARY - 31-Dec-2025
================================================================================

📊 Overall Statistics:
  Total Schools: 758
  Schools Using: 444 (58.6%)
  Zero Usage: 314 (41.4%)
  Total Modules: 44,260
  Total Hours: 4,171.62
  Avg per School: 5.50 hours

🏆 Top 5 Districts:
  1. LUCKNOW                    -  3,260 modules
  2. AGRA                       -  2,690 modules
  3. MUZAFFARNAGAR              -  1,950 modules
  4. FATEHPUR                   -  1,673 modules
  5. BASTI                      -  1,666 modules

================================================================================

📊 Generating Excel report...
✓ Excel report saved: ICT_Report_20251231_123456.xlsx

📈 Generating visualization...
✓ Visualization saved: ICT_Dashboard_20251231_123456.png

✅ All reports generated successfully!
   📊 Excel: output\ICT_Report_20251231_123456.xlsx
   📈 Dashboard: output\ICT_Dashboard_20251231_123456.png

🎉 Success! Check the 'output' folder for your reports.
```

---

## 🔧 Common CMD Commands for D:\ICT

### Navigate to Project:
```cmd
D:
cd D:\ICT\ict_report_generator
```

### Check Python:
```cmd
python --version
```

### Install Dependencies:
```cmd
pip install -r requirements.txt
```

### Run Report Generator:
```cmd
python generate_report.py
```

### List Files in Input:
```cmd
dir input
```

### List Generated Reports:
```cmd
dir output
```

### Open Output Folder:
```cmd
start output
```

### Clear Screen:
```cmd
cls
```

---

## ⚠️ Troubleshooting in CMD

### Problem 1: "python is not recognized"
```cmd
# Solution: Add Python to PATH or use full path
C:\Python311\python.exe generate_report.py
```

### Problem 2: "No module named pandas"
```cmd
# Solution: Install dependencies
pip install pandas openpyxl matplotlib seaborn
```

### Problem 3: "Permission denied"
```cmd
# Solution: Run CMD as Administrator
# Right-click CMD → Run as Administrator
```

### Problem 4: "No Excel file found"
```cmd
# Check if file is in input folder
dir input

# If empty, copy your Excel file there
```

### Problem 5: Can't find output files
```cmd
# Open output folder
start output

# Or list files
dir output
```

---

## 💡 Pro Tips for CMD

### 1. Create Desktop Shortcut:
```cmd
Create a .bat file on Desktop:
@echo off
D:
cd D:\ICT\ict_report_generator
python generate_report.py
pause
```

### 2. Quick Navigation:
```cmd
# Save this as a .bat file
@echo off
D:
cd D:\ICT\ict_report_generator
cmd
```

### 3. Auto-open Reports:
Add to run_windows.bat:
```cmd
@echo off
python generate_report.py
start output
pause
```

---

## 📋 Quick Reference Card

```
┌─────────────────────────────────────────────────┐
│         ICT REPORT GENERATOR - CHEAT SHEET      │
├─────────────────────────────────────────────────┤
│ Navigate:    D: && cd D:\ICT\ict_report_gen...  │
│ Check Python: python --version                  │
│ Install:     pip install -r requirements.txt    │
│ Run:         python generate_report.py          │
│ Quick Run:   run_windows.bat (double-click)     │
│ View Output: start output                       │
└─────────────────────────────────────────────────┘
```

---

## 🎯 First Time Complete Setup

Copy-paste these commands one by one in CMD:

```cmd
REM Navigate to D drive
D:

REM Go to ICT folder
cd D:\ICT\ict_report_generator

REM Check Python installation
python --version

REM Install dependencies (first time only)
pip install -r requirements.txt

REM Run the report generator
python generate_report.py

REM Open output folder to see reports
start output
```

---

## 🚀 Daily Usage (After First Setup)

Just these 3 commands:

```cmd
D:
cd D:\ICT\ict_report_generator
python generate_report.py
```

**OR** just double-click `run_windows.bat` 🎉

---

## 📞 Need Help?

### Check Installation:
```cmd
python --version
pip list | findstr pandas
```

### View All Installed Packages:
```cmd
pip list
```

### Reinstall Everything:
```cmd
pip uninstall pandas openpyxl matplotlib seaborn -y
pip install -r requirements.txt
```

---

**You're all set for D:\ICT! 🎊**

**Just place Excel file in 'input' and run! 🚀**
