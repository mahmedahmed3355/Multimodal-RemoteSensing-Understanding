from airflow.decorators import task
from src.scripts.evaluate_model import evaluate_model

@task
def eval_task(model_dir: str, test_data_path: str):
    """
    Airflow task: Evaluate the trained model on a validation or test dataset.
    """
    print(f"[INFO] Evaluating model from {model_dir}")
    metrics = evaluate_model(model_dir, test_data_path)
    print(f"[INFO] Evaluation metrics: {metrics}")
    return metrics

