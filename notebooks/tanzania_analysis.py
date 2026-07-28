# Tanzania Climate EDA
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv('data/tanzania.csv')
df = df.replace(-999, np.nan)
df['Date'] = pd.to_datetime(df['YEAR'].astype(str) + df['DOY'].astype(str).str.zfill(3), format='%Y%j')
df['Month'] = df['Date'].dt.month

monthly_temp = df.groupby('Month')['T2M'].mean()
print(f"Tanzania avg temp: {df['T2M'].mean():.1f}°C")

fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(monthly_temp.index, monthly_temp.values, color='teal')
ax.set_title('Tanzania Monthly Average Temperature')
ax.set_xlabel('Month')
ax.set_ylabel('Temperature (°C)')
plt.tight_layout()
plt.savefig('reports/tanzania_temperature.png', dpi=150)
df.to_csv('data/tanzania_clean.csv', index=False)
print("Tanzania done")
