# Environmental Data Analysis
# Author: Tisha Sharma, LPU
# Simple data analysis script

import pandas as pd
import numpy as np

print("="*60)
print("ENVIRONMENTAL DATA ANALYSIS")
print("="*60)

# Load data
df = pd.read_csv('../data/environmental_data.csv')
print("\n1. Data loaded successfully!")
print(f"   Total records: {len(df)}")

# Basic information
print("\n2. Dataset Overview:")
print(df.head())

# Check data quality
print("\n3. Data Quality Check:")
print(f"   Missing values: {df.isnull().sum().sum()}")
print(f"   Duplicate rows: {df.duplicated().sum()}")

# City-wise statistics
print("\n4. Average AQI by City:")
city_avg = df.groupby('City')['AQI'].mean().round(2)
for city, aqi in city_avg.items():
    print(f"   {city}: {aqi}")

# Find best and worst cities
best_city = city_avg.idxmin()
worst_city = city_avg.idxmax()
print(f"\n5. Best Air Quality: {best_city} (AQI: {city_avg[best_city]})")
print(f"   Worst Air Quality: {worst_city} (AQI: {city_avg[worst_city]})")

# Save summary
summary = df.groupby('City').agg({
    'AQI': ['mean', 'min', 'max'],
    'PM2.5': 'mean',
    'PM10': 'mean',
    'Temperature': 'mean'
}).round(2)

summary.to_csv('../output/city_summary.csv')
print("\n✓ Analysis complete! Results saved to output folder.")
