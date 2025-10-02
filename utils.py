import pandas as pd

def load_clustered_data(filepath: str = "data/clustered_newegg_products.csv") -> pd.DataFrame:
    """
    Ngarkon datasetin e cluster-izuar nga një file CSV.
    """
    try:
        df = pd.read_csv(filepath)
        if 'Cluster' not in df.columns:
            raise ValueError("Kolona 'Cluster' mungon në dataset!")
        return df
    except FileNotFoundError:
        raise FileNotFoundError(f"❌ Filei '{filepath}' nuk u gjet.")
    except Exception as e:
        raise Exception(f"❌ Gabim gjatë ngarkimit të të dhënave: {str(e)}")


def get_cluster_summary(df: pd.DataFrame) -> pd.DataFrame:
    """
    Kthen një përmbledhje të cluster-ave (numri i produkteve, çmimi mesatar, maksimal dhe kategoria më e zakonshme).
    """
    summary = df.groupby('Cluster').agg({
        'Price': ['count', 'mean', 'max'],
        'Category': lambda x: x.mode()[0] if not x.mode().empty else "N/A"
    }).reset_index()
    
    summary.columns = ['Cluster', 'Product Count', 'Average Price', 'Max Price', 'Most Common Category']
    summary['Average Price'] = summary['Average Price'].round(2)
    summary['Max Price'] = summary['Max Price'].round(2)
    
    return summary


def get_products_by_cluster(df: pd.DataFrame, cluster_id: int) -> pd.DataFrame:
    """
    Filtron dhe kthen produktet që i përkasin një cluster-i të caktuar.
    """
    if 'Cluster' not in df.columns:
        raise ValueError("Kolona 'Cluster' nuk ekziston në DataFrame.")
    
    filtered = df[df['Cluster'] == cluster_id]
    return filtered.sort_values(by='Price', ascending=False)

