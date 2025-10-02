import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# Lexo datasetin e përfunduar
df = pd.read_csv("data/newegg_final_dataset_COMPLETED.csv")

# Përzgjidh kolonat për analizë
features = ['Price', 'RAM_GB', 'Storage_GB']
X = df[features]

# Normalizo të dhënat
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Llogarit SSE për Elbow Method
sse = []
k_range = range(2, 11)
for k in k_range:
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    kmeans.fit(X_scaled)
    sse.append(kmeans.inertia_)

# Shfaq Elbow Plot direkt (jo vetëm ta ruajë)
plt.figure(figsize=(8, 5))
plt.plot(k_range, sse, marker='o', linestyle='-', color='blue')
plt.title('Elbow Method for Optimal k')
plt.xlabel('Number of clusters (k)')
plt.ylabel('Sum of Squared Errors (SSE)')
plt.grid(True)
plt.tight_layout()
plt.show()
