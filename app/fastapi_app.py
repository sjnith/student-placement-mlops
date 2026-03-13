from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd
import yaml

def load_params(params_path: str) -> dict:
    with open(params_path, "r") as f:
        return yaml.safe_load(f)

app = FastAPI(title="Student Placement Prediction API", version="1.0")

class StudentData(BaseModel):
    cgpa: float
    internships: int
    projects: int
    coding_skills: int
    communication_skills: int

try:
    params = load_params('params.yaml')
    model_path = params['train']['model_path']
    model = joblib.load(model_path)
except Exception as e:
    model = None
    print(f"Warning: Model not found or error loading model: {e}")

@app.post("/predict")
def predict_placement(data: StudentData):
    if model is None:
        return {"error": "Model not loaded"}
    
    # Create dataframe for prediction
    df = pd.DataFrame([data.dict()])
    
    prediction = model.predict(df)[0]
    result = "Placed" if prediction == 1 else "Not Placed"
    
    return {"prediction": result}
