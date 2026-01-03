# ICT Lab Usage Report Generator

## 🎯 Overview / विवरण

यह tool automatically ICT Lab usage data से comprehensive reports generate करता है।

This tool automatically generates comprehensive reports from ICT Lab usage data.

---

## 📋 Features / विशेषताएं

✅ **Automatic Report Generation** - Excel file डालो, report मिलेगी!
✅ **4 Excel Sheets** - Executive Summary, District-wise, Top Schools, Zero Usage
✅ **Visual Dashboard** - 6 comprehensive charts
✅ **Color Coding** - Red (100% zero), Yellow (75%+ zero), Green (0% zero)
✅ **Complete Statistics** - सभी calculations automatic

---

## 🚀 Installation / इंस्टालेशन

### Step 1: Python Install करें
```bash
# Check if Python is installed
python --version

# If not installed, download from: https://www.python.org/downloads/
```

### Step 2: Dependencies Install करें
```bash
# Terminal/Command Prompt में:
cd ict_report_generator
pip install -r requirements.txt
```

---

## 📂 Usage / उपयोग

### बहुत आसान - सिर्फ 3 Steps!

**Step 1:** अपनी Excel file को `input` folder में रखें
```
ict_report_generator/
  └── input/
      └── your_data_file.xlsx  👈 यहाँ रखें
```

**Step 2:** Script चलाएं
```bash
python generate_report.py
```

**Step 3:** Output देखें!
```
ict_report_generator/
  └── output/
      ├── ICT_Report_YYYYMMDD_HHMMSS.xlsx
      └── ICT_Dashboard_YYYYMMDD_HHMMSS.png
```

---

## 📊 Output Reports / आउटपुट रिपोर्ट्स

### Excel Report (4 Sheets):

1. **Executive Summary** 
   - Overall statistics
   - Usage distribution
   - Key metrics

2. **District-wise Summary**
   - All districts
   - Sorted by zero usage % (highest to lowest)
   - Color coded for easy identification

3. **Top 50 Schools**
   - Best performing schools
   - Ranked by modules completed

4. **Zero Usage Schools**
   - Complete list of schools not using ICT labs
   - Sorted by district

### Visual Dashboard (PNG):
- Usage pie chart
- Top districts by modules
- Usage distribution by hours
- Districts with 100% zero usage
- Top districts by hours
- Module completion distribution

---

## 📁 File Structure / फाइल संरचना

```
ict_report_generator/
├── input/                  # Excel files यहाँ रखें
├── output/                 # Reports यहाँ generate होंगी
├── generate_report.py      # Main script
├── requirements.txt        # Dependencies
└── README.md              # This file
```

---

## 🔧 Advanced Usage / एडवांस्ड उपयोग

### Multiple Files Process करना:
- `input` folder में multiple Excel files रख सकते हैं
- Script आपसे पूछेगी कौन सी file process करनी है

### Custom Output Location:
Python code में modify करें:
```python
generator.generate_all_reports(output_dir='custom_folder')
```

---

## 📊 Required Excel Format / जरूरी Excel फॉर्मेट

आपकी Excel file में ये columns होने चाहिए:
- `District`
- `Block`
- `School Name`
- `Serial Key`
- `Total Module`
- `Total Time Spent` (format: "X Hours Y Minutes Z Seconds")

---

## 💡 Tips & Tricks

1. **Regular Reports**: हर week नया data डालकर trends देख सकते हैं
2. **Backup**: पुरानी reports backup करके रखें comparison के लिए
3. **Multiple Runs**: Same file को बार-बार run कर सकते हैं (नई timestamp के साथ save होगी)

---

## ❓ Troubleshooting

### Error: "No module named 'pandas'"
```bash
pip install pandas openpyxl matplotlib seaborn
```

### Error: "Permission denied"
```bash
# Windows में:
python generate_report.py

# Linux/Mac में:
chmod +x generate_report.py
python3 generate_report.py
```

### Error: "File not found"
- Check करें कि Excel file `input` folder में है
- File name में special characters ना हों

---

## 🎨 Customization / कस्टमाइजेशन

### Colors Change करना:
```python
# generate_report.py में line ~150-155:
highlight_red = PatternFill(start_color="YOUR_COLOR", ...)
```

### Top Schools Count बदलना:
```python
# Line ~245:
schools_top = self.df.nlargest(100, 'Total Module')  # 50 से 100 किया
```

---

## 📞 Support

Questions? Issues? Contact करें या GitHub issue create करें।

---

## 📜 License

Free to use for educational and government purposes.

---

## ✨ Version History

**v1.0.0** - Initial Release
- Complete report generation
- Visual dashboards
- Color-coded summaries

---

**Made with ❤️ for Uttar Pradesh Education Department**

**Happy Report Generation! 🎉**
