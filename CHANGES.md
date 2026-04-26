# Changelog

All notable changes to this project are documented in this file.

## [0.1.0] - 2026-04-26

### Added

- Initial project scaffolding for an Airflow-based ML training pipeline.
- Docker Compose stack including Airflow webserver, Airflow scheduler, Airflow initialization service, and a PostgreSQL metadata database.
- Custom Airflow image build via `Dockerfile`.
- DAG `ml_training_pipeline` in `dags/data-analysis.py` with four `PythonOperator` tasks: `load_dataset`, `clean_dataset`, `train_model`, and `evaluate_and_export`.
- Data processing flow using `pandas` and `scikit-learn`: California Housing dataset ingestion, missing value handling, feature standardization, linear regression model training, and metric export (`MSE`, `R2`).
- Artifact persistence in `data/`: `raw.csv`, `cleaned.csv`, `model.pkl`, and `metrics.json`.
- Utility scripts for local workflow: `utils/run.sh` and `utils/install-airflow.sh`.
- Python project metadata and lock files: `pyproject.toml`, `uv.lock`, and `requirements.txt`.
