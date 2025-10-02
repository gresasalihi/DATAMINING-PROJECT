# visualizations/price_boxplot_by_cluster.py

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Lexo dataset-in e klasterizuar
df = pd.read_csv("data/clustered_newegg_products.csv")

# Krijo boxplot për shpërndarjen e çmimit sipas cluster
plt.figure(figsize=(10, 6))
sns.boxplot(
    data=df,
    x="Cluster",
    y="Price",
    hue="Cluster",             # ⬅️ Kjo zgjidh paralajmërimin
    palette="Set2",
    legend=False               # ⬅️ Mos shfaq legjendë dy herë
)

# Titulli dhe etiketat
plt.title("Distribution of Product Prices by Cluster")
plt.xlabel("Cluster")
plt.ylabel("Price (USD)")

# Ruaj opsionalisht imazhin si file për raport
# plt.savefig("outputs/price_boxplot_by_cluster.png", dpi=300)

# Shfaq grafikën
plt.tight_layout()
plt.show()
