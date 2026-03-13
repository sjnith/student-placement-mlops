import pandas as pd
import numpy as np
import yaml
import joblib
import mlflow
import json
import os
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

def load_params(params_path: str) -> dict:
    with open(params_path, "r") as f:
        return yaml.safe_load(f)

def eval_metrics(actual, pred):
    acc = accuracy_score(actual, pred)
    prec = precision_score(actual, pred)
    rec = recall_score(actual, pred)
    f1 = f1_score(actual, pred)
    return acc, prec, rec, f1

def evaluate_model():
    """Evaluate trained model on test data and log metrics to MLflow."""
    params = load_params('params.yaml')
    test_path = params['data']['test_path']
    target_col = params['base']['target_col']
    model_path = params['train']['model_path']
    
    test_df = pd.read_csv(test_path)
    X_test = test_df.drop(columns=[target_col])
    y_test = test_df[target_col]
    
    clf = joblib.load(model_path)
    
    # MLflow tracking (we use the last active run if possible, or start a new eval run)
    mlflow.set_experiment("student-placement-prediction")
    
    with mlflow.start_run(run_name="Evaluation"):
        predictions = clf.predict(X_test)
        
        (acc, prec, rec, f1) = eval_metrics(y_test, predictions)
        
        print(f"RandomForestClassifier metrics: \n Accuracy: {acc} \n Precision: {prec} \n Recall: {rec} \n F1 Score: {f1}")
        
        mlflow.log_metric("accuracy", acc)
        mlflow.log_metric("precision", prec)
        mlflow.log_metric("recall", rec)
        mlflow.log_metric("f1_score", f1)
        
        # Save metrics locally
        metrics = {
            "accuracy": acc,
            "precision": prec,
            "recall": rec,
            "f1_score": f1
        }
        
        os.makedirs("mlruns", exist_ok=True)
        with open("mlruns/metrics.json", "w") as f:
            json.dump(metrics, f, indent=4)

if __name__ == '__main__':
    evaluate_model()
