# Ethiopia Climate EDA
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv('data/ethiopia.csv')
print(f"Ethiopia data: {len(df)} rows")

# Clean -999 values
df = df.replace(-999, np.nan)
print(f"Missing after cleaning: {df.isna().sum().sum()}")

# Convert date
df['Date'] = pd.to_datetime(df['YEAR'].astype(str) + df['DOY'].astype(str).str.zfill(3), format='%Y%j')
df['Month'] = df['Date'].dt.month

# Statistics
print("\nTemperature stats:")
print(df['T2M'].describe())

# Monthly average temperature
monthly_temp = df.groupby('Month')['T2M'].mean()
print("\nMonthly avg temp:")
print(monthly_temp)

# Plot
fig, axes = plt.subplots(2, 1, figsize=(12, 8))
axes[0].plot(df['Date'], df['T2M'], color='red', alpha=0.5, linewidth=0.5)
axes[0].set_title('Ethiopia Daily Temperature (2015-2026)')
axes[0].set_ylabel('Temperature (°C)')

axes[1].bar(monthly_temp.index, monthly_temp.values, color='orange')
axes[1].set_title('Ethiopia Monthly Average Temperature')
axes[1].set_ylabel('Temperature (°C)')
axes[1].set_xlabel('Month')
plt.tight_layout()
plt.savefig('reports/ethiopia_temperature.png', dpi=150)
print("Charts saved")

# Save cleaned data
df.to_csv('data/ethiopia_clean.csv', index=False)
print("Cleaned data saved")
