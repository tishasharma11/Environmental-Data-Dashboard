# 🌍 Environmental Data Dashboard

**Author:** Tisha Sharma  
**Institution:** Lovely Professional University (LPU)  
**Project Duration:** February 2025  
**Technologies:** Python, Pandas, Matplotlib

---

## 📋 Project Overview

This project analyzes air quality data across 5 major Indian cities (Delhi, Mumbai, Bangalore, Chennai, Kolkata) for February 2025. The analysis includes data cleaning, statistical analysis, and visualizations.

### What This Project Does:
✅ Analyzes air quality data (AQI, PM2.5, PM10)  
✅ Compares pollution levels across cities  
✅ Creates easy-to-understand visualizations  
✅ Generates statistical summaries  

---

## 📊 Dataset Information

- **Cities**: 5 major Indian cities
- **Time Period**: February 2025 (30 days)
- **Total Records**: 150 data points
- **Parameters**: AQI, PM2.5, PM10, Temperature

---

## 📁 Project Structure

```
Environmental-Data-Dashboard/
├── README.md                    # This file
├── requirements.txt             # Required packages
│
├── data/
│   └── environmental_data.csv   # Original dataset
│
├── code/
│   ├── analysis.py              # Data analysis script
│   └── visualizations.py        # Creates charts
│
├── output/
│   └── city_summary.csv         # Analysis results
│
└── images/
    ├── 01_city_aqi_comparison.png
    ├── 02_aqi_trends.png
    └── 03_pm_comparison.png
```

---

## 🛠️ How to Run This Project

### Step 1: Install Python Packages
```bash
pip install -r requirements.txt
```

### Step 2: Run Analysis
```bash
cd code
python analysis.py
```

### Step 3: Create Visualizations
```bash
python visualizations.py
```

---

## 📸 Visualizations

### 1. City-wise Air Quality Comparison
![City Comparison](images/01_city_aqi_comparison.png)

Shows average AQI for each city with color-coded air quality levels.

### 2. Air Quality Trends Over Time
![Trends](images/02_aqi_trends.png)

Daily AQI trends for all cities throughout February.

### 3. PM2.5 vs PM10 Relationship
![PM Comparison](images/03_pm_comparison.png)

Shows the relationship between different pollution particles.

---

## 🔍 Key Findings

1. **Bangalore** has the best air quality (Average AQI: ~60)
2. **Delhi** has the worst air quality (Average AQI: ~150)
3. Strong relationship between PM2.5 and PM10 levels
4. Air quality varies significantly across cities

---

## 🔧 Technologies Used

- **Python 3.8+**
- **Pandas** - Data analysis
- **Matplotlib** - Visualizations
- **Seaborn** - Statistical plots
- **NumPy** - Numerical operations

---

## 👩‍💻 About the Author

**Tisha Sharma**  
🎓 Student at Lovely Professional University (LPU)  

### Skills Demonstrated:
- Data Analysis with Pandas
- Data Visualization
- Python Programming
- Statistical Analysis

---

## 📄 Requirements

```
pandas>=1.5.0
matplotlib>=3.6.0
seaborn>=0.12.0
numpy>=1.23.0
```

---

## 🚀 Future Improvements

- [ ] Add more cities
- [ ] Include more time periods
- [ ] Add weather correlation analysis
- [ ] Create interactive dashboard

---

## 📞 Contact

- **Email**: your-email@example.com
- **GitHub**: github.com/your-username
- **LinkedIn**: linkedin.com/in/your-profile

---

**⭐ If you like this project, please give it a star!**

---

*Project created as part of Data Science portfolio*
