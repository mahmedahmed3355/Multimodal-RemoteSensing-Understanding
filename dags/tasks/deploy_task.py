import os
from airflow.decorators import task
from src.utils.cloud_utils import upload_model_to_gcs

@task
def deploy_task(model_dir: str, gcs_bucket: str):
    """
    Airflow task: Upload the fine-tuned model to GCS for serving or future use.
    """
    print(f"[INFO] Deploying model from {model_dir} to bucket: {gcs_bucket}")
    upload_model_to_gcs(model_dir, gcs_bucket)
    print("[INFO] Model deployment successful.")
    return f"gs://{gcs_bucket}/{os.path.basename(model_dir)}"

