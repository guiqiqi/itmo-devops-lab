# ITMO DevOps Lab: Airflow + Spark + Observability (Lab4)

This branch contains the Lab4 version of the project.

Base stack:
- Airflow (pipeline orchestration)
- Spark (distributed processing)

Lab4 extension:
- Loki + Alloy for log collection
- Prometheus for metrics collection
- Grafana for visualization

## What Was Done in Lab4

According to `lab4.txt`, the task required:
- Connect log collection to Loki and/or metric export to Prometheus for Spark
- Build a Grafana dashboard with two simple panels using configured datasources

Implemented in this branch:
- Added `loki` and `alloy` services to `docker-compose.yaml`
- Added `prometheus` and `statsd-exporter` services to `docker-compose.yaml`
- Added `grafana` service to `docker-compose.yaml`
- Added log scraping config in `alloy.conf` for:
  - Airflow task logs (`/opt/logs/dag_id=*/run_id=*/task_id=*/*.log`)
  - Spark logs (`/opt/spark/logs/*.log`)
- Added Prometheus targets in `prometheus.yml` (scrape `statsd-exporter:9102`)
- Enabled Airflow StatsD metrics export to `statsd-exporter` via environment variables in compose

## Services

Main services in current compose setup:
- `airflow-webserver`
- `airflow-scheduler`
- `postgres`
- `spark-master`
- `spark-worker`
- `loki`
- `alloy`
- `statsd-exporter`
- `prometheus`
- `grafana`

## Key Config Files

- `docker-compose.yaml` — orchestration for Airflow/Spark and observability stack
- `alloy.conf` — log sources and forwarding to Loki
- `prometheus.yml` — scrape configuration for Prometheus

## Run

```bash
docker compose build
docker compose up airflow-init
docker compose up -d
```

UIs:
- Airflow: `http://localhost:8080`
- Prometheus: `http://localhost:9090`
- Grafana: `http://localhost:3000`
- Spark Master UI: `http://localhost:4040`

Default Airflow credentials:
- Username: `airflow`
- Password: `airflow`

## Lab4 Result (Grafana)

### 1) Spark logs from Loki datasource

![Grafana panel: Spark Loki log errors](screenshots/grafana-spark-loki-log-errors.png)

### 2) DAG duration metric from Prometheus datasource

![Grafana panel: Prometheus DAG duration](screenshots/grafana-prometheus-dags-duration.png)

## Repository Layout

- `dags/` — Airflow DAGs
- `spark/` — Spark application
- `data/` — generated artifacts and datasets
- `screenshots/` — Lab4 dashboard screenshots
- `utils/` — helper scripts
- `Dockerfile` — custom Airflow image

## Stop

```bash
docker compose down
```
