
import os
import pandas as pd

# In-memory storage for the dataframes
df_feat = None
df_class = None
df_edges = None

# Resolve the data directory relative to this file (works regardless of CWD)
_DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data')


def load_dataset():
    """
    Loads the Elliptic dataset into memory.
    Note: elliptic_txs_features.csv (~660 MB) is excluded from the repo on the free tier.
    Only classes, edgelist, and pre-processed files are loaded.
    """
    global df_feat, df_class, df_edges

    features_path = os.path.join(_DATA_DIR, 'elliptic_txs_features.csv')
    classes_path  = os.path.join(_DATA_DIR, 'elliptic_txs_classes.csv')
    edges_path    = os.path.join(_DATA_DIR, 'elliptic_txs_edgelist.csv')

    # Load classes (always present — small file)
    df_class = pd.read_csv(classes_path)
    df_class.columns = ['txid', 'class_label']

    # Load edges (always present — small file)
    df_edges = pd.read_csv(edges_path, header=None, names=['src', 'dst'])
    df_edges['src'] = pd.to_numeric(df_edges['src'], errors='coerce')
    df_edges['dst'] = pd.to_numeric(df_edges['dst'], errors='coerce')
    df_edges = df_edges.dropna()
    df_edges = df_edges.astype(int)

    # Load full features CSV only if it exists (excluded on Render free tier)
    if os.path.exists(features_path):
        feat_cols = ['txid'] + [f'feature{i}' for i in range(1, 167)]
        df_feat = pd.read_csv(features_path, header=None, names=feat_cols)
        print("Elliptic full feature dataset loaded into memory.")
    else:
        print("WARNING: elliptic_txs_features.csv not found. Full-feature routes will be unavailable.")
        df_feat = None

    print("Elliptic dataset (classes + edges) loaded into memory.")

def get_dataset():
    """
    Returns the loaded dataset.
    """
    return df_feat, df_class, df_edges

def get_timeline_data():
    """
    Aggregates transaction counts by time step and class.
    """
    # Join features (which has the timestep in feature1) and classes
    df = df_feat[['txid', 'feature1']].merge(df_class, on='txid')
    
    # Group by timestep and class_label
    timeline = df.groupby(['feature1', 'class_label']).size().unstack(fill_value=0)
    
    # Rename columns for clarity (1=illicit, 2=licit, unknown=unknown)
    # The actual class labels in the dataset are strings '1', '2', 'unknown'
    result = []
    for timestep, row in timeline.iterrows():
        result.append({
            "timestep": int(timestep),
            "illicit": int(row.get('1', 0)),
            "licit": int(row.get('2', 0)),
            "unknown": int(row.get('unknown', 0))
        })
    return result
