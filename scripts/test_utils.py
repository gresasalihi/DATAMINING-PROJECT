import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils import load_clustered_data, get_cluster_summary, get_products_by_cluster

print("🔄 Po ngarkohen të dhënat...")
df = load_clustered_data("data/clustered_newegg_products.csv")

print("\n📊 Përmbledhje e Cluster-ave:")
print(get_cluster_summary(df))

print("\n🛒 Produkte në Cluster 0:")
print(get_products_by_cluster(df, 0)[['Name', 'Price']].head())
