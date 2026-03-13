# 🎓 Student Placement Prediction System (End-to-End MLOps)

[![MLOps CI/CD Pipeline](https://github.com/<your-username>/student-placement-mlops/actions/workflows/ci-cd.yaml/badge.svg)](https://github.com/<your-username>/student-placement-mlops/actions)

This is a comprehensive, production-grade MLOps project that predicts whether a student will get placed based on academic performance and skill sets. It demonstrates a complete lifecycle from data ingestion to containerized deployment.

## 🏗️ Project Architecture

*   **Data Layer**: Synthetic dataset generation and versioning with **DVC**.
*   **Pipeline Layer**: Modular scripts for ingestion, preprocessing, feature engineering, and training.
*   **Tracking Layer**: Experiment management and model registry using **MLflow**.
*   **Serving Layer**: High-performance REST API built with **FastAPI**.
*   **UI Layer**: User-friendly dashboard for predictions using **Streamlit**.
*   **DevOps Layer**: **Docker** for containerization and **GitHub Actions** for CI/CD.

## 📁 Repository Structure

```text
student-placement-mlops/
├── .github/workflows/       # CI/CD pipeline definitions
├── app/                     # Serving logic (FastAPI & Streamlit)
├── data/                    # Data storage (Tracked by DVC)
├── src/                     # ML pipeline source code
├── models/                  # Trained model artifacts
├── params.yaml              # Global configuration parameters
├── requirements.txt         # Project dependencies
├── Dockerfile               # Container definition
├── docker-compose.yml       # Multi-container orchestration
└── README.md                # Documentation
```

## 🚀 Quick Start

### 1. Environment Setup
```bash
# Clone the repository
git clone https://github.com/<your-username>/student-placement-mlops.git
cd student-placement-mlops

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Run the ML Pipeline
```bash
# Generate synthetic data
python generate_data.py

# Execute pipeline steps
python src/data_ingestion.py
python src/data_preprocessing.py
python src/feature_engineering.py
python src/train_model.py
python src/evaluate_model.py
```

### 3. Track Experiments (MLflow)
Launch the MLflow UI to compare runs:
```bash
mlflow ui
```

### 4. Direct Local Launch
Run both the API and UI simultaneously:
```bash
# Terminal 1: FastAPI
python -m uvicorn app.fastapi_app:app --host 0.0.0.0 --port 8000

# Terminal 2: Streamlit
python -m streamlit run app/streamlit_app.py --server.port 8501
```

## 🐳 Dockerization

Build and run the entire stack with a single command:
```bash
docker-compose up --build
```
*   **UI**: http://localhost:8501
*   **API**: http://localhost:8000/docs

## 🛡️ CI/CD with GitHub Actions

The provided `.github/workflows/ci-cd.yaml` automatically:
1.  Sets up the Python environment.
2.  Installs dependencies.
3.  Runs the full training pipeline to verify code integrity.
4.  Builds the Docker image.

## 🌐 Deployment

This project is configured for easy deployment on **Railway** or **Heroku**. Simply connect your GitHub repository and ensure the `Dockerfile` is detected.

---
Developed as a complete MLOps demonstration.
