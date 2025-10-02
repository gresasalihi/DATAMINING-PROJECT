import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
import os

# Rruga absolute për CSV (bazuar në strukturën tënde)
DATA_PATH = os.path.join("data", "newegg_final_dataset_COMPLETED.csv")
OUTPUT_PATH = os.path.join("data", "clustered_newegg_products.csv")

# 1. Leximi i dataset-it përfundimtar
df = pd.read_csv(DATA_PATH)

# 2. Zgjedhja e veçorive për clustering
features = ['Price', 'RAM_GB', 'Storage_GB']
X = df[features]

# 3. Normalizimi i të dhënave
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 4. KMeans me k = 3 (mund ta ndërroni bazuar në elbow plot)
optimal_k = 3
kmeans = KMeans(n_clusters=optimal_k, random_state=42, n_init=10)
clusters = kmeans.fit_predict(X_scaled)

# 5. Shto rezultatet në dataframe
df['Cluster'] = clusters

# 6. Llogarit silhouette score
score = silhouette_score(X_scaled, clusters)
print(f"✅ Silhouette Score: {score:.3f}")

# 7. Ruaj dataset-in e grupuar
df.to_csv(OUTPUT_PATH, index=False)
print(f"✅ Dataset-i me cluster u ruajt: {OUTPUT_PATH}")
