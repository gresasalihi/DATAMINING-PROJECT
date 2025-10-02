import pandas as pd
import sys
import os

# Import matplotlib configuration
try:
    from matplotlib_config import plt, sns, MATPLOTLIB_AVAILABLE, SEABORN_AVAILABLE
except ImportError:
    # Fallback if matplotlib_config is not available
    import matplotlib
    matplotlib.use('Agg')
    try:
        import matplotlib.pyplot as plt
        import seaborn as sns
        MATPLOTLIB_AVAILABLE = True
        SEABORN_AVAILABLE = True
    except ImportError as e:
        print(f"Warning: matplotlib/seaborn not available: {e}")
        MATPLOTLIB_AVAILABLE = False
        SEABORN_AVAILABLE = False
        plt = None
        sns = None

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score
import sklearn
from typing import Any

def get_kmeans_n_init() -> Any:
    version = tuple(map(int, sklearn.__version__.split('.')[:2]))
    if version >= (1, 4):
        return 'auto'
    return 10

def elbow_plot(data, figsize=(16, 8), dpi=100):
    if not MATPLOTLIB_AVAILABLE or plt is None:
        print("Error: matplotlib is not available.")
        return None
    required_cols = {'Price', 'RAM_GB', 'Storage_GB'}
    if not required_cols.issubset(data.columns):
        print(f"Error: Data missing required columns: {required_cols - set(data.columns)}")
        return None
    try:
        features = ['Price', 'RAM_GB', 'Storage_GB']
        X = data[features]
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)
        sse = []
        k_range = range(2, 11)
        n_init: Any = get_kmeans_n_init()
        for k in k_range:
            kmeans = KMeans(n_clusters=k, random_state=42, n_init=n_init)
            kmeans.fit(X_scaled)
            sse.append(kmeans.inertia_)
        fig, ax = plt.subplots(figsize=figsize, dpi=dpi)
        ax.plot(k_range, sse, marker='o', linestyle='-', color='blue')
        ax.set_title('Elbow Method for Optimal k')
        ax.set_xlabel('Number of clusters (k)')
        ax.set_ylabel('Sum of Squared Errors (SSE)')
        ax.grid(True)
        fig.tight_layout()
        return fig
    except Exception as e:
        print(f"Error creating elbow plot: {e}")
        return None

def pca_cluster_plot(data, figsize=(16, 8), dpi=100):
    if not MATPLOTLIB_AVAILABLE or plt is None:
        print("Error: matplotlib is not available.")
        return None
    required_cols = {'Price', 'RAM_GB', 'Storage_GB', 'Cluster'}
    if not required_cols.issubset(data.columns):
        print(f"Error: Data missing required columns: {required_cols - set(data.columns)}")
        return None
    try:
        features = ['Price', 'RAM_GB', 'Storage_GB']
        X = data[features]
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)
        pca = PCA(n_components=2)
        X_pca = pca.fit_transform(X_scaled)
        data = data.copy()
        data['PCA1'] = X_pca[:, 0]
        data['PCA2'] = X_pca[:, 1]
        fig, ax = plt.subplots(figsize=figsize, dpi=dpi)
        clusters = data['Cluster'].unique()
        colors = ['#4F8EF7', '#F78E69', '#6DD47E', '#B76CF7', '#F76C6C', '#6CF7E6', '#F7E96C', '#A6A6A6', '#F7B36C', '#6C7AF7']
        for i, cluster in enumerate(clusters):
            clustered_data = data[data['Cluster'] == cluster]
            ax.scatter(clustered_data['PCA1'], clustered_data['PCA2'],
                       color=colors[i % len(colors)], label=f'Cluster {cluster}', s=120, alpha=0.8, edgecolors='w', linewidths=2)
        ax.set_title('PCA Plot of Clusters', fontsize=20, fontweight='bold')
        ax.set_xlabel('Principal Component 1')
        ax.set_ylabel('Principal Component 2')
        ax.legend()
        ax.grid(True, linestyle='--', alpha=0.6)
        fig.tight_layout()
        return fig
    except Exception as e:
        print(f"Error creating PCA cluster plot: {e}")
        return None

def price_boxplot_by_cluster(data, figsize=(16, 8), dpi=100):
    if not MATPLOTLIB_AVAILABLE or not SEABORN_AVAILABLE or plt is None or sns is None:
        print("Error: matplotlib or seaborn is not available.")
        return None
    required_cols = {'Price', 'Cluster'}
    if not required_cols.issubset(data.columns):
        print(f"Error: Data missing required columns: {required_cols - set(data.columns)}")
        return None
    try:
        fig, ax = plt.subplots(figsize=figsize, dpi=dpi)
        sns.boxplot(
            data=data,
            x='Cluster',
            y='Price',
            hue='Cluster',
            palette='Set2',
            ax=ax
        )
        ax.set_title('Distribution of Product Prices by Cluster', fontsize=20, fontweight='bold')
        ax.set_xlabel('Cluster')
        ax.set_ylabel('Price (USD)')
        fig.tight_layout()
        return fig
    except Exception as e:
        print(f"Error creating price boxplot: {e}")
        return None

def silhouette_score_plot(data, figsize=(16, 8), dpi=100):
    if not MATPLOTLIB_AVAILABLE or plt is None:
        print("Error: matplotlib is not available.")
        return None
    required_cols = {'Price', 'RAM_GB', 'Storage_GB'}
    if not required_cols.issubset(data.columns):
        print(f"Error: Data missing required columns: {required_cols - set(data.columns)}")
        return None
    try:
        features = ['Price', 'RAM_GB', 'Storage_GB']
        X = data[features]
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)
        k_values = range(2, 11)
        scores = []
        n_init: Any = get_kmeans_n_init()
        for k in k_values:
            kmeans = KMeans(n_clusters=k, random_state=42, n_init=n_init)
            labels = kmeans.fit_predict(X_scaled)
            score = silhouette_score(X_scaled, labels)
            scores.append(score)
        fig, ax = plt.subplots(figsize=figsize, dpi=dpi)
        ax.plot(k_values, scores, marker='o', color='#6DD47E', linewidth=3)
        ax.set_title('Silhouette Score for Different k Values', fontsize=20, fontweight='bold')
        ax.set_xlabel('Number of clusters (k)')
        ax.set_ylabel('Silhouette Score')
        ax.grid(True, linestyle='--', alpha=0.6)
        fig.tight_layout()
        return fig
    except Exception as e:
        print(f"Error creating silhouette score plot: {e}")
        return None 