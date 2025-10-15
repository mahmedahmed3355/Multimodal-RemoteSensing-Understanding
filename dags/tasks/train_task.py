import os
from airflow.decorators import task
from src.scripts.finetuning_geoclip import finetune_geoclip

@task
def train_task(preprocessed_data_path: str, model_output_dir: str):
    """
    Airflow task: Fine-tune the GeoCLIP model on the processed remote sensing dataset.
    """
    if not os.path.exists(model_output_dir):
        os.makedirs(model_output_dir, exist_ok=True)

    print(f"[INFO] Training GeoCLIP model on data: {preprocessed_data_path}")
    finetune_geoclip(preprocessed_data_path, model_output_dir)
    print(f"[INFO] Model training completed. Saved at {model_output_dir}")
    return model_output_dir

