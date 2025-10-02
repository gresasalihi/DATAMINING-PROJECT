import pandas as pd
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt

# Lexo datasetin e klasterizuar
df = pd.read_csv("data/clustered_newegg_products.csv")

# Sigurohu që kolonat janë të sakta
features = ['Price', 'RAM_GB', 'Storage_GB']
X = df[features]

# Standardizimi i të dhënave për PCA
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Aplikimi i PCA për reduktim në 2 komponentë
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)

# Shto komponentët në dataframe për vizatim
df['PCA1'] = X_pca[:, 0]
df['PCA2'] = X_pca[:, 1]

# Vizato klasterët në planin PCA1 vs PCA2
plt.figure(figsize=(10, 6))
clusters = df['Cluster'].unique()
colors = ['blue', 'orange', 'green', 'purple', 'red', 'cyan', 'magenta', 'brown', 'gray', 'olive']

for i, cluster in enumerate(clusters):
    clustered_data = df[df['Cluster'] == cluster]
    plt.scatter(clustered_data['PCA1'], clustered_data['PCA2'],
                color=colors[i % len(colors)], label=f'Cluster {cluster}', s=60)

plt.title("PCA Plot of Clusters", fontsize=14)
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
