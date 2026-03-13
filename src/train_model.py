import pandas as pd
import numpy as np
import yaml
import os
import joblib
import mlflow
import mlflow.sklearn
from sklearn.ensemble import RandomForestClassifier

def load_params(params_path: str) -> dict:
    with open(params_path, "r") as f:
        return yaml.safe_load(f)

def train_model():
    """Train Random Forest model and log to MLflow."""
    params = load_params('params.yaml')
    train_path = params['data']['train_path']
    target_col = params['base']['target_col']
    model_path = params['train']['model_path']
    n_estimators = params['train']['n_estimators']
    max_depth = params['train']['max_depth']
    random_state = params['base']['random_state']
    
    train_df = pd.read_csv(train_path)
    X_train = train_df.drop(columns=[target_col])
    y_train = train_df[target_col]
    
    # MLflow tracking
    mlflow.set_experiment("student-placement-prediction")
    
    with mlflow.start_run():
        clf = RandomForestClassifier(n_estimators=n_estimators, max_depth=max_depth, random_state=random_state)
        clf.fit(X_train, y_train)
        
        # Log parameters
        mlflow.log_param("n_estimators", n_estimators)
        mlflow.log_param("max_depth", max_depth)
        
        # Save model locally
        os.makedirs(os.path.dirname(model_path), exist_ok=True)
        joblib.dump(clf, model_path)
        
        # Log model to MLflow registry
        mlflow.sklearn.log_model(clf, "model", registered_model_name="RandomForestClassifier")
        
        print(f"Model trained and saved to {model_path}.")

if __name__ == '__main__':
    train_model()
