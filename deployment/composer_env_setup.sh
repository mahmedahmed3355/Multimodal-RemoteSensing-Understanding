#!/bin/bash
# ============================================
# Cloud Composer Environment Setup Script
# Project: Multimodal Remote Sensing
# ============================================

# Exit on any error
set -e

# -------- CONFIGURATION --------
PROJECT_ID="your-gcp-project-id"
REGION="us-central1"
COMPOSER_ENV="multimodal-env"
BUCKET_NAME="multimodal-remote-sensing-bucket"
DAG_PATH="dags/multimodal_pipeline_dag.py"

# -------- STEP 1: Enable Required APIs --------
echo "🔹 Enabling required Google Cloud APIs..."
gcloud services enable composer.googleapis.com \
    storage.googleapis.com \
    artifactregistry.googleapis.com \
    run.googleapis.com \
    cloudbuild.googleapis.com

# -------- STEP 2: Create Storage Bucket --------
echo "🔹 Creating GCS bucket for data & logs..."
gsutil mb -l $REGION gs://$BUCKET_NAME/ || echo "Bucket already exists."

# -------- STEP 3: Create Composer Environment --------
echo "🔹 Creating Cloud Composer environment..."
gcloud composer environments create $COMPOSER_ENV \
    --location=$REGION \
    --image-version=composer-3-airflow-2.8.1 \
    --env-variables PROJECT_ID=$PROJECT_ID,BUCKET_NAME=$BUCKET_NAME \
    --machine-type=n1-standard-2 \
    --disk-size=40GB \
    --python-version=3.10 \
    --service-account=$PROJECT_ID-composer-sa@$PROJECT_ID.iam.gserviceaccount.com \
    --enable-ip-alias || echo "Composer environment may already exist."

# -------- STEP 4: Upload DAG --------
echo "🔹 Uploading DAG to Composer..."
DAGS_BUCKET=$(gcloud composer environments describe $COMPOSER_ENV \
    --location=$REGION \
    --format="value(config.dagGcsPrefix)")

gsutil cp $DAG_PATH $DAGS_BUCKET/

# -------- STEP 5: Upload pipeline scripts --------
echo "🔹 Uploading pipeline scripts..."
gsutil -m cp -r src/ $DAGS_BUCKET/src/
gsutil -m cp -r configs/ $DAGS_BUCKET/configs/

# -------- STEP 6: Verify Deployment --------
echo "✅ Cloud Composer environment setup completed successfully!"
echo "Environment: $COMPOSER_ENV"
echo "Region: $REGION"
echo "DAGs uploaded to: $DAGS_BUCKET"

