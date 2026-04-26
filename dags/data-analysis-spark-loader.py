from airflow import DAG
from airflow.providers.apache.spark.operators.spark_submit import SparkSubmitOperator

with DAG(
    dag_id="ml_pipeline_spark",
    catchup=False,
) as dag:

    spark_job = SparkSubmitOperator(
        task_id="spark_ml_job",
        application="/opt/airflow/spark/data-analysis-spark.py",
        conn_id="spark_local",
        name="spark_ml_pipeline"
    )

    spark_job  # type: ignore