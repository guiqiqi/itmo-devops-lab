FROM apache/airflow:2.7.1
WORKDIR /opt/airflow

# Install Spark
USER root
RUN apt update && apt -y install procps default-jre libre2-dev
USER airflow

# Install UV package manager
COPY requirements.txt /opt/airflow/
RUN pip install -r requirements.txt

# Copy workdir and dags
COPY ./dags/ /opt/airflow/dags/
COPY ./spark/ /opt/airflow/spark/