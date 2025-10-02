import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Lexo datasetin final
df = pd.read_csv('data/newegg_final_dataset_COMPLETED.csv')

# Zgjedh kolonën që do të analizojmë për outliers
column = 'Price'

# Llogarit kufijtë për identifikimin e outliers
Q1 = df[column].quantile(0.25)
Q3 = df[column].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

# Filtrimi i outliers
outliers = df[(df[column] < lower_bound) | (df[column] > upper_bound)]

# 🔎 Output
print(f"\n📊 Statistikat për kolonën '{column}':")
print(df[column].describe())

print(f"\n⚠️ U gjetën {len(outliers)} outliers në kolonën '{column}'.")

# Kontrollo cilën kolonë përdor për emrin e produktit
for col in df.columns:
    if 'name' in col.lower() or 'title' in col.lower():
        name_col = col
        break
else:
    name_col = column  # nëse s'gjejmë, mos përdor fare emër

if name_col != column:
    print("Shembuj të outliers:")
    print(outliers[[name_col, column]].head())
else:
    print("Shembuj të outliers:")
    print(outliers.head())

# 📈 Vizualizim me boxplot
plt.figure(figsize=(10, 6))
sns.boxplot(y=df[column])
plt.title("Boxplot i Çmimeve për Detektim të Outliers")
plt.ylabel("Price (USD)")
plt.grid(True)
plt.tight_layout()
plt.show()
