# visualizations/silhouette_score_plot.py

import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
import matplotlib.pyplot as plt

# Ngarko datasetin final
df = pd.read_csv("data/newegg_final_dataset_COMPLETED.csv")

# Përzgjidh karakteristikat për analizë
features = ['Price', 'RAM_GB', 'Storage_GB']
X = df[features]

# Normalizo të dhënat
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Llogarit Silhouette Score për vlera të ndryshme të k
k_values = range(2, 11)
scores = []

for k in k_values:
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = kmeans.fit_predict(X_scaled)
    score = silhouette_score(X_scaled, labels)
    scores.append(score)

# Shfaq grafikun
plt.figure(figsize=(8, 5))
plt.plot(k_values, scores, marker='o', color='green')
plt.title('Silhouette Score for Different k Values')
plt.xlabel('Number of clusters (k)')
plt.ylabel('Silhouette Score')
plt.grid(True)
plt.tight_layout()
plt.show()
