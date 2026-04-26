uv export --format requirements-txt > requirements.txt
docker compose build
docker compose up airflow-init
docker compose up -d