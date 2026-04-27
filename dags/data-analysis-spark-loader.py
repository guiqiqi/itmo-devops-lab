from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.providers.apache.spark.operators.spark_submit import SparkSubmitOperator
from sklearn.datasets import fetch_california_housing

import os
from datetime import datetime


DATA_DIR = "/opt/airflow/data"
RAW_DATA_PATH = os.path.join(DATA_DIR, "raw.csv")

def load_dataset():
    """
    Load dataset from sklearn and save as CSV.
    """
    if os.path.exists(RAW_DATA_PATH):
        print(f"Dataset already exists at {RAW_DATA_PATH}, skipping download.")
        return

    dataset = fetch_california_housing(as_frame=True)
    df = dataset.frame  # type: ignore

    df.to_csv(RAW_DATA_PATH, index=False)

with DAG(
    dag_id="ml_pipeline_spark",
    start_date=datetime(2024, 1, 1),
    description="ML pipeline using Spark",
    catchup=False,
) as dag:
    load_dataset_task = PythonOperator(
        task_id="load_dataset",
        python_callable=load_dataset
    )

    spark_job = SparkSubmitOperator(
        task_id="spark_ml_job",
        application="/opt/airflow/spark/data-analysis-spark.py",
        conn_id="spark_local",
        name="spark_ml_pipeline"
    )

    load_dataset_task >> spark_job  # type: ignore