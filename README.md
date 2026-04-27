# ITMO DevOps Lab: Airflow + Spark ML Pipelines (Lab2)

This repository contains the Lab2 version of the project. Compared with Lab1, it keeps the original Airflow ML pipeline and extends the stack with Apache Spark for distributed model training.

## Lab2 vs Lab1

Lab2 introduces the following changes on top of the Lab1 baseline:

- Added Spark infrastructure (`spark-master`, `spark-worker`) to `docker-compose.yaml`.
- Added a second DAG (`ml_pipeline_spark`) that runs a Spark job through `SparkSubmitOperator`.
- Added Spark application code in `spark/data-analysis-spark.py`.
- Added compatibility fixes for Spark-related dependencies and container image versions.
- Added service health checks and volume mappings to improve startup reliability and data persistence.

## Architecture

Services started by Docker Compose:

- `airflow-webserver`
- `airflow-scheduler`
- `airflow-init`
- `postgres`
- `spark-master`
- `spark-worker`

Shared folders:

- `dags/` mounted to `/opt/airflow/dags`
- `spark/` mounted to `/opt/airflow/spark`
- `data/` mounted to `/opt/airflow/data`

## Pipelines

### 1. `ml_training_pipeline` (pandas + scikit-learn)

Defined in `dags/data-analysis.py`.

Task flow:

1. `load_dataset`
2. `clean_dataset`
3. `train_model`
4. `evaluate_and_export`

Outputs:

- `data/raw.csv`
- `data/cleaned.csv`
- `data/model.pkl`
- `data/metrics.json`

### 2. `ml_pipeline_spark` (Airflow + Spark)

Defined in `dags/data-analysis-spark-loader.py`.

Task flow:

1. `load_dataset` (skips download if `data/raw.csv` already exists)
2. `spark_ml_job` (submits `/opt/airflow/spark/data-analysis-spark.py`)

Spark job output:

- `data/spark-metrics.json`

## Dependency and Version Notes

Spark integration in this lab relies on compatible versions across multiple layers:

- Docker Spark image: `apache/spark:3.5.0`
- Python package: `pyspark==3.5.0`
- Airflow provider: `apache-airflow-providers-apache-spark==4.1.1`

In `Dockerfile`, dependencies are installed with:

```bash
pip3 install --no-cache-dir "apache-airflow==${AIRFLOW_VERSION}" -r requirements.txt
```

This keeps the Airflow package version aligned with the base image and avoids pip cache side effects during image rebuilds.

## Quick Start

```bash
docker compose build
docker compose up airflow-init
docker compose up -d
```

Airflow UI:

- URL: `http://localhost:8080`
- Username: `airflow`
- Password: `airflow`

## Repository Layout

- `dags/` Airflow DAGs
- `spark/` Spark application code
- `data/` generated data and model artifacts
- `utils/run.sh` startup helper script
- `Dockerfile` custom Airflow image
- `docker-compose.yaml` local orchestration
- `requirements.txt` runtime Python dependencies

## Stop Services

```bash
docker compose down
```
