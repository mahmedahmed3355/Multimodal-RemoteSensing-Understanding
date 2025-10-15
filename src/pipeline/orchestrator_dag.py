from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator

# استيراد المهام من مجلد الـ pipeline
from pipeline.data_preprocessing import collect_data, preprocess_data
from pipeline.feature_extraction import extract_multimodal_features
from pipeline.model_training import train_model, evaluate_model
from pipeline.visualization import generate_report

# الإعدادات العامة للـ DAG
default_args = {
    'owner': 'ml_team',
    'depends_on_past': False,
    'email': ['ml_team@remotesensing.ai'],
    'email_on_failure': True,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    'remote_sensing_multimodal_orchestrator',
    default_args=default_args,
    description='Orchestrates multimodal CLIP/Flamingo pipeline for remote sensing analysis',
    schedule_interval='@daily',  # ممكن نخليها @weekly حسب السيناريو
    start_date=datetime(2025, 10, 15),
    catchup=False,
    tags=['remote-sensing', 'multimodal', 'clip', 'flamingo']
) as dag:

    # 1️⃣ جمع البيانات
    collect_task = PythonOperator(
        task_id='collect_data',
        python_callable=collect_data,
    )

    # 2️⃣ المعالجة المسبقة
    preprocess_task = PythonOperator(
        task_id='preprocess_data',
        python_callable=preprocess_data,
    )

    # 3️⃣ استخراج المميزات متعددة الوسائط
    extract_task = PythonOperator(
        task_id='extract_multimodal_features',
        python_callable=extract_multimodal_features,
    )

    # 4️⃣ تدريب أو Fine-tuning للنموذج
    train_task = PythonOperator(
        task_id='train_model',
        python_callable=train_model,
    )

    # 5️⃣ التقييم
    evaluate_task = PythonOperator(
        task_id='evaluate_model',
        python_callable=evaluate_model,
    )

    # 6️⃣ إنشاء التقرير النهائي
    report_task = PythonOperator(
        task_id='generate_report',
        python_callable=generate_report,
    )

    # 🔗 ترتيب المهام داخل الـ pipeline
    collect_task >> preprocess_task >> extract_task >> train_task >> evaluate_task >> report_task

