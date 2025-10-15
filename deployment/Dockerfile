# ===========================
# Dockerfile for Multimodal Remote Sensing
# ===========================

# ---- Base image ----
FROM python:3.10-slim

# ---- Set working directory ----
WORKDIR /app

# ---- System dependencies ----
RUN apt-get update && apt-get install -y \
    git wget curl vim build-essential libgl1-mesa-glx \
    && rm -rf /var/lib/apt/lists/*

# ---- Copy project files ----
COPY . /app

# ---- Install Python dependencies ----
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

# ---- Environment variables ----
ENV PYTHONUNBUFFERED=1
ENV PORT=8080

# ---- Expose API port ----
EXPOSE 8080

# ---- Default command ----
CMD ["uvicorn", "deployment.fastapi_app.main:app", "--host", "0.0.0.0", "--port", "8080"]

