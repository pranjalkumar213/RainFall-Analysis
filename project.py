import pandas as pd
import matplotlib.pyplot as plt

# ---------- LOAD ----------
df = pd.read_csv("C:/Users/kpran/Downloads/sub-division_rainfall_act_dep_1901-2015.csv")

print("Before Cleaning:\n")
print(df.info())

# ---------- CLEANING ----------
df = df.drop_duplicates()

df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

for col in df.columns:
    if df[col].dtype == 'object':
        df[col] = df[col].astype(str).str.replace(",", "", regex=False).str.strip()

df = df.apply(pd.to_numeric, errors='coerce')
df = df.fillna(df.mean(numeric_only=True))

print("\nAfter Cleaning:\n")
print(df.info())

df.to_csv("cleaned_rainfall_data.csv", index=False)

# ---------- IDENTIFY COLUMNS ----------
print("\nColumns:", df.columns)

subdivision = [c for c in df.columns if "sub" in c][0]
year = [c for c in df.columns if "year" in c][0]

# Monthly columns (Jan–Dec)
months = [c for c in df.columns if c not in [subdivision, year]]

#------------ OBJECTIVE 1 -------------
#To analyze the annual rainfall trend from 1901 to 2015.

df['annual_total'] = df[months].sum(axis=1)

year_data = df.groupby(year)['annual_total'].mean()

plt.figure()
year_data.plot()
plt.title("Annual Rainfall Trend")
plt.xlabel("Year")
plt.ylabel("Rainfall")
plt.show()

# ---------- OBJECTIVE 2 ----------
#To study the average monthly rainfall distribution.
monthly_avg = df[months].mean()

plt.figure()
monthly_avg.plot(kind='bar')
plt.title("Average Monthly Rainfall")
plt.xticks(rotation=45)
plt.show()

# ---------- OBJECTIVE 3 ----------
#To understand long-term rainfall patterns using a 5-year moving average.
rolling_avg = year_data.rolling(window=5).mean()

plt.figure()
rolling_avg.plot()
plt.title("5-Year Moving Average Rainfall Trend")
plt.xlabel("Year")
plt.ylabel("Rainfall")
plt.show()

# ---------- OBJECTIVE 4 ----------
# To identify the top 10 years with highest rainfall values.
top_years = year_data.sort_values(ascending=False).head(10)

plt.figure()
top_years.plot(kind='bar')
plt.title("Top 10 Rainfall Years")
plt.xticks(rotation=45)
plt.show()

# ---------- OBJECTIVE 5 ----------
# To examine the distribution and variation of annual rainfall data.
plt.figure()
plt.hist(df['annual_total'], bins=20)
plt.title("Distribution of Annual Rainfall")
plt.xlabel("Rainfall")
plt.ylabel("Frequency")
plt.show()

#--------------- OBJECTIVE 6 ----------
# To analyze the rainfall contribution of major months using a pie chart.
plt.figure()
df[months].mean().head(6).plot(kind='pie', autopct='%1.1f%%')
plt.title("Rainfall Share (Top Months)")
plt.ylabel("")
plt.show()
