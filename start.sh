#!/bin/bash
# Start FastAPI in the background
uvicorn app.fastapi_app:app --host 0.0.0.0 --port 8000 &

# Start Streamlit in the foreground
streamlit run app/streamlit_app.py --server.port=8501 --server.address=0.0.0.0
