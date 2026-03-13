# Student Placement Prediction System with MLOps

This is an end-to-end Machine Learning Operations (MLOps) project that predicts whether a student will get placed based on their academic and skill features.

## Project Architecture

This project demonstrates a complete MLOps workflow utilizing the following tools:
* **MLflow**: Experiment tracking and model registry.
* **DVC**: Dataset versioning (connected to Dagshub).
* **FastAPI**: REST API for model serving.
* **Streamlit**: Web User Interface.
* **Docker / Docker Compose**: Containerization.
* **GitHub Actions**: CI/CD pipeline automation.
* **Railway**: Cloud Deployment target.

## Directory Structure

```text
student-placement-mlops/
├── data/                    # Contains raw and processed CSV data (tracked by DVC)
├── notebooks/               # Jupyter notebooks for EDA and experimentation
├── src/                     # Source code for the ML pipeline
│   ├── data_ingestion.py    # Loads the raw dataset
│   ├── data_preprocessing.py # Handles missing values and data splits
│   ├── feature_engineering.py# Applies scaling/transformations
│   ├── train_model.py       # Trains RandomForest and logs to MLflow
│   ├── evaluate_model.py    # Evaluates the model and logs metrics
├── app/                     # Serving and UI applications
│   ├── fastapi_app.py       # Exposes the /predict API endpoint
│   ├── streamlit_app.py     # Provides the user-friendly interface
├── models/                  # Local storage for serialized models (.joblib)
├── mlruns/                  # MLflow tracking directory (if local)
├── .github/workflows/       # GitHub Actions YAML files
├── dvc.yaml                 # DVC pipeline configuration (optional, currently using standard DVC tracking)
├── params.yaml              # Configuration parameters for model and data
├── requirements.txt         # Python dependencies
├── Dockerfile               # Instructions to build the Docker image
├── docker-compose.yml       # Docker Compose setup
├── start.sh                 # Entry script for the Docker container
└── README.md                # This documentation file
```

## Step-by-Step Setup Guide

### 1. Clone the repository
```bash
git clone <your-repository-url>
cd student-placement-mlops
```

### 2. Install dependencies
It's recommended to use a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Generate Data
Generate the initial synthetic dataset for the project:
```bash
python generate_data.py
```

### 4. Running the ML Pipeline & MLflow Tracking
You can run the pipeline scripts sequentially to train the model. The training script will automatically log parameters, metrics, and the model to MLflow.

```bash
python src/data_ingestion.py
python src/data_preprocessing.py
python src/feature_engineering.py
python src/train_model.py
python src/evaluate_model.py
```

To view the MLflow UI:
```bash
mlflow ui
```
Then open `http://localhost:5000` in your browser.

### 5. Using DVC for Dataset Versioning
DVC (Data Version Control) tracks changes to your large data files.

Initialize DVC (if not already done):
```bash
dvc init
```

Track the dataset:
```bash
dvc add data/placement_data.csv
```

Connect to Dagshub Remote (Replace `<url>` with your Dagshub DVC URL):
```bash
dvc remote add -d dagshub <url>
dvc push
```

### 6. Running the Applications Locally

**Run the FastAPI Prediction Service:**
```bash
uvicorn app.fastapi_app:app --host 0.0.0.0 --port 8000 --reload
```
You can test the API by going to `http://localhost:8000/docs`.

**Run the Streamlit UI (in a separate terminal):**
```bash
streamlit run app/streamlit_app.py
```
This will open the web interface at `http://localhost:8501`.

### 7. Building and Running with Docker

Make sure Docker is installed and running on your system.

Build the container:
```bash
docker build -t placement-mlops .
```

Run the container (exposes both API and UI):
```bash
docker run -p 8000:8000 -p 8501:8501 placement-mlops
```
Access the UI at `http://localhost:8501` and the API at `http://localhost:8000`.

Alternatively, use Docker Compose:
```bash
docker-compose up --build
```

### 8. Deploying to Railway
1. Push your code to GitHub.
2. Sign up and log in to [Railway](https://railway.app/).
3. Create a New Project -> Deploy from GitHub repo.
4. Select `student-placement-mlops`.
5. Railway will automatically detect the Dockerfile, build it, and deploy both the UI and API. 
6. Generate a domain in Railway's Network settings to access your live applications.
