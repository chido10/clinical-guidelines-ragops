# Clinical Guidelines RAGOps – Dockerfile
# Purpose: containerise the Streamlit clinical assistant app
# Base image: Python 3.11 slim (lightweight)
FROM python:3.11-slim

# Prevent Python from buffering stdout/stderr
ENV PYTHONUNBUFFERED=1

# Set work directory inside the container
WORKDIR /app

# Install system dependencies (if needed by unstructured, etc.)
# NOTE: This is minimal; can be extended later if required.
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy only requirements first (for better Docker layer caching)
COPY requirements.txt /app/requirements.txt

# Install Python dependencies
RUN pip install --no-cache-dir -r /app/requirements.txt

# Copy the rest of the project code into the image
COPY . /app

# Expose Streamlit default port
EXPOSE 8501

# Default environment variables expected by the app
# (Override with real secrets at runtime, not in the image)
ENV OPENAI_API_KEY="" \
    OPENAI_API_BASE="https://api.openai.com/v1" \
    OPENAI_MODEL="gpt-4.1-mini"

# NOTE: Langfuse keys should also be provided at runtime when needed:
#   LANGFUSE_PUBLIC_KEY
#   LANGFUSE_SECRET_KEY
#   LANGFUSE_BASE_URL

# Set the default command to run the Streamlit clinical assistant app
# --server.address=0.0.0.0 is required for Docker
CMD ["streamlit", "run", "app/clinical_assistant_app.py", "--server.port=8501", "--server.address=0.0.0.0"]
