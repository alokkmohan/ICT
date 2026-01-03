# तुरंत शुरू करें (Quick Start Guide)

## 🚀 सिर्फ 5 मिनट में Reports Generate करें!

### पहली बार Setup (One-time):

#### Step 1: Python Install करें
1. https://www.python.org/downloads/ पर जाएं
2. Latest Python download करें
3. Install करते समय **"Add Python to PATH"** checkbox ✅ जरूर करें

#### Step 2: Dependencies Install करें
```bash
# Command Prompt या Terminal खोलें
cd ict_report_generator
pip install -r requirements.txt
```

---

### हर बार Reports Generate करने के लिए:

#### Option 1: Windows Users (आसान तरीका)
1. अपनी Excel file को `input` folder में copy करें
2. `run_windows.bat` file पर double-click करें
3. Done! Reports `output` folder में मिलेंगी

#### Option 2: Manual तरीका (All Operating Systems)
```bash
# Command Prompt/Terminal में:
cd ict_report_generator
python generate_report.py
```

---

## 📂 Folder Setup

```
ict_report_generator/
│
├── input/                      👈 STEP 1: Excel file यहाँ रखें
│   └── your_data.xlsx
│
├── output/                     👈 STEP 3: Reports यहाँ मिलेंगी
│   ├── ICT_Report_*.xlsx
│   └── ICT_Dashboard_*.png
│
├── generate_report.py          👈 STEP 2: इसे run करें
├── run_windows.bat             👈 या Windows में इसे double-click करें
└── README.md
```

---

## 💡 Important Tips

### ✅ क्या करें:
- Excel file का नाम कुछ भी हो सकता है
- एक ही file को बार-बार run कर सकते हैं
- पुरानी reports automatic save रहेंगी (timestamp के साथ)

### ❌ क्या ना करें:
- Excel file में columns के नाम change ना करें
- Script चलते समय Excel file ना खोलें
- `input` folder में multiple files होंगी तो select करने को कहेगी

---

## 📊 Output क्या मिलेगा?

### Excel Report में:
1. **Executive Summary** - Overall statistics
2. **District-wise Summary** - सभी 77 districts का data
3. **Top 50 Schools** - Best performers
4. **Zero Usage Schools** - जिन्होंने use नहीं किया

### PNG Dashboard में:
- 6 different charts
- Color-coded data
- Easy to understand visuals

---

## ❓ Common Problems & Solutions

### Problem 1: "Python not found"
**Solution:** Python install करें और PATH में add करें

### Problem 2: "No Excel file found"
**Solution:** Excel file `input` folder में रखें

### Problem 3: "Permission denied"
**Solution:** 
```bash
# Linux/Mac में:
chmod +x run_linux_mac.sh
./run_linux_mac.sh
```

### Problem 4: Dependencies install nahi ho रहे
**Solution:**
```bash
# Internet connection check करें
# Phir try करें:
pip install --upgrade pip
pip install -r requirements.txt
```

---

## 🎯 Example Run

```bash
$ python generate_report.py

================================================================================
ICT LAB USAGE REPORT GENERATOR
================================================================================

📂 Loading data from: input/exported_Data29-12-2025.xlsx
✓ Data loaded successfully!
  Total Schools: 758
  Total Districts: 77

================================================================================
ICT LAB USAGE SUMMARY - 29-Dec-2025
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
✓ Excel report saved: output/ICT_Report_20251229_123456.xlsx

📈 Generating visualization...
✓ Visualization saved: output/ICT_Dashboard_20251229_123456.png

✅ All reports generated successfully!
   Excel: output/ICT_Report_20251229_123456.xlsx
   Dashboard: output/ICT_Dashboard_20251229_123456.png
```

---

## 📞 Need Help?

- README.md पढ़ें (detailed guide)
- Script के comments पढ़ें
- Error messages ध्यान से पढ़ें (solution बताती हैं)

---

**🎉 Happy Report Generation!**

**Note:** पहली बार थोड़ा time लगेगा setup में। उसके बाद हर report सिर्फ 10-15 seconds में बनेगी!
