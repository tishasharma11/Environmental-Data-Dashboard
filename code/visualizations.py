# Environmental Data Visualizations
# Author: Tisha Sharma, LPU
# Simple visualization script

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("="*60)
print("GENERATING VISUALIZATIONS")
print("="*60)

# Set style
sns.set_style("whitegrid")

# Load data
df = pd.read_csv('../data/environmental_data.csv')
df['Date'] = pd.to_datetime(df['Date'])

# Visualization 1: City-wise Average AQI
print("\n[1/3] Creating AQI comparison chart...")
plt.figure(figsize=(10, 6))
city_avg = df.groupby('City')['AQI'].mean().sort_values()
plt.bar(city_avg.index, city_avg.values, color='steelblue', alpha=0.8)
plt.xlabel('City', fontsize=12, fontweight='bold')
plt.ylabel('Average AQI', fontsize=12, fontweight='bold')
plt.title('Average Air Quality Index by City\nFebruary 2025', fontsize=14, fontweight='bold')
plt.xticks(rotation=45)
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('../images/01_city_aqi_comparison.png', dpi=300)
plt.close()
print("   ✓ Saved: 01_city_aqi_comparison.png")

# Visualization 2: AQI Trend Over Time
print("\n[2/3] Creating AQI trend chart...")
plt.figure(figsize=(12, 6))
for city in df['City'].unique():
    city_data = df[df['City'] == city]
    plt.plot(city_data['Date'], city_data['AQI'], marker='o', label=city, linewidth=2)

plt.xlabel('Date', fontsize=12, fontweight='bold')
plt.ylabel('AQI', fontsize=12, fontweight='bold')
plt.title('Air Quality Trends - February 2025', fontsize=14, fontweight='bold')
plt.legend()
plt.grid(True, alpha=0.3)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('../images/02_aqi_trends.png', dpi=300)
plt.close()
print("   ✓ Saved: 02_aqi_trends.png")

# Visualization 3: PM2.5 vs PM10
print("\n[3/3] Creating PM2.5 vs PM10 chart...")
plt.figure(figsize=(10, 6))
for city in df['City'].unique():
    city_data = df[df['City'] == city]
    plt.scatter(city_data['PM2.5'], city_data['PM10'], label=city, alpha=0.6, s=80)

plt.xlabel('PM2.5 (µg/m³)', fontsize=12, fontweight='bold')
plt.ylabel('PM10 (µg/m³)', fontsize=12, fontweight='bold')
plt.title('PM2.5 vs PM10 Relationship', fontsize=14, fontweight='bold')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('../images/03_pm_comparison.png', dpi=300)
plt.close()
print("   ✓ Saved: 03_pm_comparison.png")

print("\n" + "="*60)
print("✓ All visualizations created successfully!")
print("="*60)
