# ITMO DevOps Lab: Airflow ML Training Pipeline

This repository contains a local Apache Airflow setup that orchestrates a complete machine learning workflow with `pandas` and `scikit-learn`.

The pipeline downloads the California Housing dataset, performs preprocessing, trains a linear regression model, evaluates model quality, and exports artifacts to a shared data directory.

## What This Project Does

- Runs an end-to-end ML workflow as an Airflow DAG (`ml_training_pipeline`)
- Uses Docker Compose to provide a reproducible local Airflow environment
- Persists generated datasets, model files, and metrics under `data/`

## Pipeline Overview

The DAG is defined in `dags/data-analysis.py` and executes these tasks in sequence:

1. `load_dataset`
   Fetches California Housing data from `sklearn.datasets` and saves it to `data/raw.csv`.

2. `clean_dataset`
   Loads raw CSV data, fills missing values with column means, standardizes feature columns with `StandardScaler`, and writes the result to `data/cleaned.csv`.

3. `train_model`
   Trains a `LinearRegression` model on cleaned features and saves it as `data/model.pkl`.

4. `evaluate_and_export`
   Runs inference on the cleaned dataset, computes `MSE` and `R2`, and exports metrics to `data/metrics.json`.

## Tech Stack

- Apache Airflow 2.7.1
- Python 3.8+
- pandas
- scikit-learn
- Docker + Docker Compose
- PostgreSQL (Airflow metadata DB)

## Repository Layout

- `dags/` Airflow DAG definitions
- `data/` Generated datasets and model artifacts
- `utils/run.sh` Convenience script for exporting dependencies and launching services
- `utils/install-airflow.sh` Helper script for local Airflow installation with constraints
- `docker-compose.yaml` Airflow service orchestration
- `Dockerfile` Custom Airflow image build instructions

## Quick Start (Docker Compose)

### 1. Build and initialize Airflow

```bash
docker compose build
docker compose up airflow-init
```

### 2. Start services

```bash
docker compose up -d
```

### 3. Open Airflow UI

- URL: `http://localhost:8080`
- Default username: `airflow`
- Default password: `airflow`

### 4. Run the DAG

- Enable or trigger `ml_training_pipeline` from the UI
- Wait for all four tasks to complete successfully

### 5. Inspect outputs

Generated artifacts are written to `data/`:

- `raw.csv`
- `cleaned.csv`
- `model.pkl`
- `metrics.json`

## Notes

- This setup is intended for local development and lab usage, not production.
- The DAG uses `schedule_interval=None`, so runs are manual unless schedule settings are updated.
- Airflow metadata is stored in PostgreSQL via a Docker volume (`postgres-db-volume`).

## Stop Services

```bash
docker compose down
```
