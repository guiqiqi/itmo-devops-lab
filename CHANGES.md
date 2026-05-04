# Changelog

All notable changes to this project are documented in this file.

## [0.3.0] - 2026-05-04

### Added

- CI/CD workflow for Lab3 in `.github/workflows/lab3-ci.yml` with staged jobs: `test -> build -> deploy` and an additional manual cleanup job `clear`.
- Manual pipeline control via `workflow_dispatch` with `action` input (`deploy` or `clear`) to support explicit deploy and one-time environment cleanup.
- Runner targeting for all jobs using `runs-on: [self-hosted, home]` so pipeline execution is pinned to the tagged self-hosted environment.

### Changed

- Deployment policy now follows branch-based rules: auto deploy is enabled only for `lab3`, `main`, and `development` branches; other branches are excluded from automatic deploy.
- Build policy was tightened to skip automatic image builds for branches with `feature/` prefix while keeping build available for allowed branches and manual deploy runs.
- Test policy was moved to an always-on gate (runs on every push) with synthetic checks for required project directories (`dags/`, `spark/`) to fail fast before build/deploy.

### CI/CD Design Notes (Lab3)

- Pipeline is split into clear gates to reduce risk: lightweight test first, then image build, then deployment.
- Branch strategy is encoded in job-level conditions (`if`) so behavior is deterministic and visible in code rather than implicit in runner state.
- Manual `clear` action is isolated from normal deploy flow to avoid accidental environment teardown during routine pushes.
- Self-hosted runner + local Docker Compose deploy keeps Lab3 close to the target runtime and validates real service startup, not only YAML syntax.

## [0.2.0] - 2026-04-27

### Added

- Spark infrastructure in Docker Compose (`spark-master`, `spark-worker`) and Spark code directory mounting.
- New DAG `ml_pipeline_spark` in `dags/data-analysis-spark-loader.py`.
- Spark ML job implementation in `spark/data-analysis-spark.py`.
- Dataset download guard in Spark loader DAG to skip redundant downloads when `raw.csv` already exists.

### Changed

- Project scope expanded from a single Airflow + pandas/scikit-learn pipeline to a dual pipeline setup (classic + Spark).
- Runtime dependency set updated for Spark integration.

### Fixed

- Added `start_date` and `description` to DAG definitions to improve scheduler behavior and observability (`fac246e`).
- Simplified Docker image provisioning by removing unnecessary system package (`libre2-dev`) (`e370a3d`).
- Standardized the `Dockerfile` install command to `pip3 install --no-cache-dir "apache-airflow==${AIRFLOW_VERSION}" -r requirements.txt` (`e370a3d`).
- Resolved Spark/provider compatibility issues by explicitly pinning `pyspark==3.5.0` and `apache-airflow-providers-apache-spark==4.1.1` (`09a4302`, `147a17f`, `5cd4b80`).
- Added health check for `spark-worker` and improved data persistence via volume mapping (`12bda64`, `36bda98`).

### Lessons Learned from Fix Commits

- Version management must be treated as a compatibility matrix, not independent upgrades. Spark image version, `pyspark`, and Airflow Spark provider should be pinned together and changed in one focused fix path.
- Keep fix commits small and scoped. Narrow commits (`one issue -> one fix`) made regression tracing much faster during Lab2 stabilization.
- Be strict with variable names in build commands. A typo in the Airflow version placeholder (for example `${AIRFLOW_VE[DRSION}`) can break builds in non-obvious ways. Use the exact form `${AIRFLOW_VERSION}`.
- Use `--no-cache-dir` in container pip installs for reproducible rebuilds and cleaner dependency troubleshooting, especially when validating dependency fixes repeatedly.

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
