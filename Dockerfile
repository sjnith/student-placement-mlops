FROM python:3.10-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first to leverage Docker cache
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY app/ app/
COPY models/ models/
COPY params.yaml .

# Expose ports for FastAPI and Streamlit
EXPOSE 8000
EXPOSE 8501

# Run a start script to launch both services
COPY start.sh .
RUN chmod +x start.sh

CMD ["./start.sh"]
