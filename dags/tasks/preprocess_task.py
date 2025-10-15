import os
from airflow.decorators import task
from src.scripts.data_preprocessing import preprocess_data

@task
def preprocess_task(input_path: str, output_path: str):
    """
    Airflow task: Run preprocessing on raw satellite images and metadata.
    """
    if not os.path.exists(output_path):
        os.makedirs(output_path, exist_ok=True)

    print(f"[INFO] Starting preprocessing: {input_path} -> {output_path}")
    preprocess_data(input_path, output_path)
    print("[INFO] Preprocessing completed successfully.")
    return output_path

