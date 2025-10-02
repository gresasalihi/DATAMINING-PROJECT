import pandas as pd
import re
import os

# Leximi i CSV-së origjinale
df = pd.read_csv("data/newegg_academic_products.csv")

# Heq rreshtat që nuk kanë çmim
df = df[df["Price"].notnull() & df["Price"].str.strip().ne("")]

# Pastrim i kolonës së çmimit
def clean_price(price):
    price = price.replace("$", "").replace(",", "").replace('"', '').strip()
    try:
        return float(price)
    except ValueError:
        return None

df["Price"] = df["Price"].apply(clean_price)
df = df[df["Price"].notnull()]  # Hiq rreshtat ku konvertimi nuk ka funksionuar

# Inicializo kolonat e reja për analizë
df["Brand"] = ""
df["Model"] = ""
df["RAM"] = ""
df["Storage"] = ""
df["OS"] = ""

# Funksione për nxjerrje informacioni nga emri
def extract_brand(name):
    return name.split()[0]

def extract_model(name):
    parts = name.split()
    return " ".join(parts[1:4]) if len(parts) > 3 else ""

def extract_ram(name):
    match = re.search(r"(\d+\s*GB)\s*RAM", name, re.IGNORECASE)
    return match.group(1).replace(" ", "") if match else ""

def extract_storage(name):
    match = re.search(r"(\d+\s*GB|\d+\s*TB)\s*(SSD|Storage|ROM)?", name, re.IGNORECASE)
    return match.group(1).replace(" ", "") if match else ""

def extract_os(name):
    match = re.search(r"(Android\s?\d+|iOS\s?\d+|Windows\s?\d+)", name, re.IGNORECASE)
    return match.group(0).strip() if match else ""

# Apliko për çdo rresht
for index, row in df.iterrows():
    name = row["Name"]
    df.at[index, "Brand"] = extract_brand(name)
    df.at[index, "Model"] = extract_model(name)
    df.at[index, "RAM"] = extract_ram(name)
    df.at[index, "Storage"] = extract_storage(name)
    df.at[index, "OS"] = extract_os(name)

# Ruaj datasetin e pastruar
output_path = "data/newegg_cleaned_products.csv"
os.makedirs("data", exist_ok=True)
df.to_csv(output_path, index=False)
print(f"✅ Cleaned data saved to: {output_path}")
