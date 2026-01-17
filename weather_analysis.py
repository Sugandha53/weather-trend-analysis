import pandas as pd
import matplotlib.pyplot as plt
import os

# =========================
# Load Data
# =========================
df = pd.read_csv("data/india_weather.csv")

# Fix Indian date format
df['time'] = pd.to_datetime(df['time'], dayfirst=True)

# Extract year & month
df['year'] = df['time'].dt.year
df['month'] = df['time'].dt.month

# Ensure outputs folder exists
os.makedirs("outputs", exist_ok=True)

# =========================
# 1️⃣ Monthly Average Temperature
# =========================
monthly_avg_temp = df.groupby('month')['tavg'].mean()

plt.figure()
monthly_avg_temp.plot(kind='line', marker='o')
plt.title("Average Monthly Temperature (Delhi)")
plt.xlabel("Month")
plt.ylabel("Temperature (°C)")
plt.grid(True)

plt.savefig("outputs/monthly_avg_temperature.png")
plt.show()
plt.close()

print("✅ Saved & shown: monthly_avg_temperature.png")

# =========================
# 2️⃣ Monthly Average Rainfall
# =========================
monthly_rainfall = df.groupby('month')['prcp'].mean()

plt.figure()
monthly_rainfall.plot(kind='bar')
plt.title("Average Monthly Rainfall (Delhi)")
plt.xlabel("Month")
plt.ylabel("Rainfall (mm)")
plt.grid(axis='y')

plt.savefig("outputs/monthly_avg_rainfall.png")
plt.show()
plt.close()

print("✅ Saved & shown: monthly_avg_rainfall.png")








