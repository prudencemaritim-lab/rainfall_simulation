import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the dataset
df = pd.read_csv('rainfall_data.csv')

# 2. Data Preparation: Combine Year and Month into a datetime object
# Note: Ensure 'Month' is numeric (1-12). If it's text, you'll need to map it first.
df['Date'] = pd.to_datetime(df[['Year', 'Month']].assign(DAY=1))

# --- Visualization 1: Line Chart (Rainfall Over Time) ---
plt.figure(figsize=(12, 6))
sns.lineplot(data=df, x='Date', y='Precipitation')
plt.title('Rainfall Trends Over Time')
plt.xlabel('Year')
plt.ylabel('Precipitation (mm)')
plt.show()

# --- Visualization 2: Line Chart (Temp vs Rainfall) ---
fig, ax1 = plt.subplots(figsize=(12, 6))

ax2 = ax1.twinx()
sns.lineplot(data=df, x='Date', y='Temperature', ax=ax1, color='orange', label='Temp')
sns.lineplot(data=df, x='Date', y='Precipitation', ax=ax2, color='blue', label='Rainfall', alpha=0.6)

ax1.set_ylabel('Temperature (°C)', color='orange')
ax2.set_ylabel('Precipitation (mm)', color='blue')
plt.title('Temperature vs. Rainfall Over Time')
plt.show()

# --- Visualization 3: Bar Chart (Average Monthly Rainfall) ---
monthly_avg = df.groupby('Month')['Precipitation'].mean().reset_index()
plt.figure(figsize=(10, 5))
sns.barplot(data=monthly_avg, x='Month', y='Precipitation', palette='viridis')
plt.title('Average Monthly Rainfall')
plt.show()

# --- Visualization 4: Scatter Plot (Rainfall vs Temp) ---
plt.figure(figsize=(8, 6))
sns.scatterplot(data=df, x='Precipitation', y='Temperature', alpha=0.5)
sns.regplot(data=df, x='Precipitation', y='Temperature', scatter=False, color='red') # Adds trend line
plt.title('Correlation: Rainfall vs. Temperature')
plt.show()