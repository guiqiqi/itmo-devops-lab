FROM apache/airflow:2.7.1
WORKDIR /opt/airflow
COPY dags/ /opt/airflow/dags/

# Install UV package manager
COPY requirements.txt /opt/airflow/
RUN pip install -r requirements.txt