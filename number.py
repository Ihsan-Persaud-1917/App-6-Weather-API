import pandas as pd
from matplotlib import pyplot as plt
import numpy as np

num = 1
if num <= 9:
    selected_path = f"data/TG_STAID00000{num}.txt"
elif num <= 99:
    selected_path = f"data/TG_STAID0000{num}.txt"
elif num <= 999:
    selected_path = f"data/TG_STAID000{num}.txt"
elif num <= 9999:
    selected_path = f"data/TG_STAID00{num}.txt"

df = pd.read_csv(selected_path, skiprows=20, parse_dates=['    DATE'])

entered_date = pd.to_datetime('19881025', format='%Y%m%d')

df['TG0'] = df['   TG'].mask(df['   TG']==-9999, np.nan)
df['TG'] = df['TG0'] / 10
df['Fahrenheit'] = df['TG'] * (9/5) + 32

filtered_date = df[df['    DATE'] == entered_date]

print(df.columns)
print(df)


avg_temp = df['TG'].mean().__round__(2)
min_temp = df['TG'].min().__round__(2)
max_temp = df['TG'].max().__round__(2)

print(f"Average temperature for Station {num}: {avg_temp}")
print(f"Lowest recorded temperature for Station {num}: {min_temp}")
print(f"Highest recorded temperature for Station {num}: {max_temp}")

df['TG'].hist()
plt.show()

df[100:1000].plot(x='    DATE', y='TG', figsize=(15, 3))
plt.show()