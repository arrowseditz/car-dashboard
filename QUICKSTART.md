# 📋 Quick Start Guide

## Setup और चलाना

### Step 1: Dependencies Install करें
```bash
cd "C:\Users\singh\Documents\cars_dashboard"
pip install -r requirements.txt
```

### Step 2: Dashboard चलाएं
```bash
streamlit run dashboard.py
```

### Step 3: Browser में खुलेगा
```
http://localhost:8501
```

---

## 🎯 Dashboard का उपयोग

### Sidebar में Filters
1. **Select Brands**: अलग-अलग कार ब्रांड चुनें
2. **Price Range**: कीमत का रेंज चुनें (स्लाइडर से)

### Main Features

#### 📊 KPI Cards (ऊपर)
- **Total Sales**: कुल बिक्री
- **Avg Price**: औसत कीमत
- **Avg Rating**: औसत रेटिंग
- **Avg Mileage**: औसत माइलेज
- **Avg Power**: औसत पावर

#### 📈 Charts
1. **Sales by Brand**: हर ब्रांड की बिक्री
2. **Price vs Sales**: कीमत vs बिक्री मात्रा
3. **Rating Distribution**: रेटिंग्स की तुलना
4. **Mileage vs Price**: माइलेज vs कीमत
5. **Power vs Price**: पावर vs कीमत
6. **Price Categories**: कीमत श्रेणियों में बिक्री

#### 🏆 Top 10 Cars
सबसे ज्यादा बिकने वाली कारें

#### 📊 Detailed Data Table
सभी कार्स का पूरा डेटा

---

## 📁 Project Files

```
cars_dashboard/
├── dashboard.py           ← Main dashboard (यहाँ से चलाएं)
├── data_analyzer.py       ← Data analysis tools
├── requirements.txt       ← Dependencies
├── README.md             ← Full documentation
└── QUICKSTART.md         ← यह फाइल
```

---

## 💡 Tips

- Brands select करके competition analyze करें
- Price slider से market segments देखें
- Charts पर hover करके details देखें
- Data table को sort करें अलग-अलग columns से

---

## 🔧 Advanced: Python Script से Analysis

```python
from data_analyzer import CarsDataAnalyzer

analyzer = CarsDataAnalyzer(r'd:\download\archive\final_cars_dataset.csv')

# Brand statistics
print(analyzer.get_brand_stats())

# Top 10 cars
print(analyzer.get_top_cars(10))

# Price segments
print(analyzer.get_price_segments())

# Summary
print(analyzer.get_summary_report())
```

चलाने के लिए:
```bash
python data_analyzer.py
```

---

## ⚠️ Troubleshooting

**Issue**: `ModuleNotFoundError: No module named 'streamlit'`
**Solution**: 
```bash
pip install -r requirements.txt
```

**Issue**: CSV file not found
**Solution**: सुनिश्चित करें कि CSV है: `d:\download\archive\final_cars_dataset.csv`

**Issue**: Port already in use
**Solution**:
```bash
streamlit run dashboard.py --server.port 8502
```

---

## 📚 Data Dictionary

| Column | Description | Type |
|--------|-------------|------|
| Brand | कार निर्माता | Text |
| Car_Name | कार का नाम | Text |
| Price_Lakhs | कीमत (लाखों में) | Number |
| Rating | ग्राहक रेटिंग (1-5) | Number |
| Safety_Stars | सेफ्टी रेटिंग | Number |
| Mileage_kmpl | माइलेज (किमी/लीटर) | Number |
| Power_BHP | इंजन पावर | Number |
| Sales_FY2024 | FY2024 में बिक्री | Number |

---

**Happy Analyzing!** 🎉
