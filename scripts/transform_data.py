import pandas as pd
import os
import re

# Lexo të dhënat e pastruara
df = pd.read_csv("data/newegg_cleaned_products.csv")

# Konverto RAM në GB (numerik)
def convert_ram(ram):
    if isinstance(ram, str) and "GB" in ram.upper():
        return int(re.sub("[^0-9]", "", ram))
    return None

df["RAM_GB"] = df["RAM"].apply(convert_ram)

# Konverto Storage në GB (numerik)
def convert_storage(storage):
    if isinstance(storage, str):
        if "TB" in storage.upper():
            return int(float(re.sub("[^0-9.]", "", storage)) * 1024)  # 1TB = 1024 GB
        elif "GB" in storage.upper():
            return int(re.sub("[^0-9]", "", storage))
    return None

df["Storage_GB"] = df["Storage"].apply(convert_storage)

# Sigurohu që çmimi është float
df["Price"] = df["Price"].astype(float)

# Ruaj datasetin përfundimtar
output_path = "data/newegg_final_dataset_perfect.csv"
os.makedirs("data", exist_ok=True)
df.to_csv(output_path, index=False)
print(f"✅ Final transformed dataset saved to: {output_path}")
