#!/bin/bash
# Start FastAPI in the background on port 8000
uvicorn app.fastapi_app:app --host 0.0.0.0 --port 8000 &

# Use Railway's injected PORT environment variable, or fallback to 8501 locally
UI_PORT=${PORT:-8501}

# Start Streamlit in the foreground
streamlit run app/streamlit_app.py --server.port=$UI_PORT --server.address=0.0.0.0
