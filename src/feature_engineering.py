import pandas as pd
import yaml
from sklearn.preprocessing import StandardScaler
import os

def load_params(params_path: str) -> dict:
    with open(params_path, "r") as f:
        return yaml.safe_load(f)

def build_features():
    """Apply feature engineering to train and test sets."""
    params = load_params('params.yaml')
    train_path = params['data']['train_path']
    test_path = params['data']['test_path']
    target_col = params['base']['target_col']
    
    train_df = pd.read_csv(train_path)
    test_df = pd.read_csv(test_path)
    
    X_train = train_df.drop(columns=[target_col])
    y_train = train_df[target_col]
    X_test = test_df.drop(columns=[target_col])
    y_test = test_df[target_col]
    
    # Scaler
    scaler = StandardScaler()
    X_train_scaled = pd.DataFrame(scaler.fit_transform(X_train), columns=X_train.columns)
    X_test_scaled = pd.DataFrame(scaler.transform(X_test), columns=X_test.columns)
    
    X_train_scaled[target_col] = y_train.values
    X_test_scaled[target_col] = y_test.values
    
    X_train_scaled.to_csv(train_path, index=False)
    X_test_scaled.to_csv(test_path, index=False)
    
    print("Feature engineering completed.")

if __name__ == '__main__':
    build_features()
