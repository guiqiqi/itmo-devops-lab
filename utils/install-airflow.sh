export AIRFLOW_VERSION=2.7.1         
export PYTHON_VERSION=$(python --version | cut -d " " -f 2 | cut -d "." -f 1-2)
export CONSTRAINT_URL="https://raw.githubusercontent.com/apache/airflow/constraints-${AIRFLOW_VERSION}/constraints-${PYTHON_VERSION}.txt"
CXXFLAGS="-std=c++17" CFLAGS="-std=c11" uv pip install "apache-airflow==${AIRFLOW_VERSION}" --constraint "${CONSTRAINT_URL}"