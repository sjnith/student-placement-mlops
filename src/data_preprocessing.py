import pandas as pd
import numpy as np
import yaml
import os
from sklearn.model_selection import train_test_split

def load_params(params_path: str) -> dict:
    with open(params_path, "r") as f:
        return yaml.safe_load(f)

def preprocess_data():
    """Load data, handle missing values, and scale."""
    params = load_params('params.yaml')
    raw_data_path = params['data']['raw_data_path']
    processed_data_path = params['data']['processed_data_path']
    train_path = params['data']['train_path']
    test_path = params['data']['test_path']
    test_size = params['data']['test_size']
    random_state = params['base']['random_state']
    
    # Load dataset
    df = pd.read_csv(raw_data_path)
    
    # Handle missing values
    df.dropna(inplace=True)
    
    os.makedirs(os.path.dirname(processed_data_path), exist_ok=True)
    df.to_csv(processed_data_path, index=False)
    
    # Train test split
    train_df, test_df = train_test_split(df, test_size=test_size, random_state=random_state)
    
    train_df.to_csv(train_path, index=False)
    test_df.to_csv(test_path, index=False)
    
    print(f"Preprocessed data saved. Train shape: {train_df.shape}, Test shape: {test_df.shape}")

if __name__ == '__main__':
    preprocess_data()
