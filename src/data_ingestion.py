import pandas as pd
import yaml
import os

def load_params(params_path: str) -> dict:
    """Load configurations from params.yaml."""
    with open(params_path, "r") as f:
        params = yaml.safe_load(f)
    return params

def ingest_data() -> None:
    """Load raw dataset."""
    params = load_params('params.yaml')
    raw_data_path = params['data']['raw_data_path']
    
    print(f"Loading data from {raw_data_path}")
    df = pd.read_csv(raw_data_path)
    print(f"Data shape: {df.shape}")
    
    return df

if __name__ == '__main__':
    ingest_data()
