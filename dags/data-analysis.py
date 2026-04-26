from airflow import DAG
from airflow.operators.python import PythonOperator

import os
import json
import pickle
from datetime import datetime

import pandas as pd
from sklearn.datasets import fetch_california_housing
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score


# Paths inside container
DATA_DIR = "/opt/airflow/data"
RAW_DATA_PATH = os.path.join(DATA_DIR, "raw.csv")
CLEAN_DATA_PATH = os.path.join(DATA_DIR, "cleaned.csv")
MODEL_PATH = os.path.join(DATA_DIR, "model.pkl")
RESULT_PATH = os.path.join(DATA_DIR, "metrics.json")

# Ensure data directory exists
os.makedirs(DATA_DIR, exist_ok=True)


def load_dataset():
    """
    Load dataset from sklearn and save as CSV.
    """
    dataset = fetch_california_housing(as_frame=True)
    df = dataset.frame  # type: ignore

    df.to_csv(RAW_DATA_PATH, index=False)


def clean_dataset():
    """
    Clean dataset:
    - Fill missing values
    - Standardize features
    """
    df = pd.read_csv(RAW_DATA_PATH)

    # Fill missing values with column mean
    df = df.fillna(df.mean())

    # Separate features and target
    X = df.drop(columns=["MedHouseVal"])
    y = df["MedHouseVal"]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    df_clean = pd.DataFrame(X_scaled, columns=X.columns)
    df_clean["target"] = y

    df_clean.to_csv(CLEAN_DATA_PATH, index=False)


def train_model():
    """
    Train a regression model and save it.
    """
    df = pd.read_csv(CLEAN_DATA_PATH)

    X = df.drop(columns=["target"])
    y = df["target"]

    model = LinearRegression()
    model.fit(X, y)

    with open(MODEL_PATH, "wb") as f:
        pickle.dump(model, f)


def evaluate_and_export():
    """
    Evaluate model and export metrics.
    """
    df = pd.read_csv(CLEAN_DATA_PATH)

    X = df.drop(columns=["target"])
    y = df["target"]

    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)

    predictions = model.predict(X)

    mse = mean_squared_error(y, predictions)
    r2 = r2_score(y, predictions)

    results = {
        "mse": float(round(mse, 4)),
        "r2_score": float(round(r2, 4))
    }

    with open(RESULT_PATH, "w") as f:
        json.dump(results, f, indent=4)

    print("=== Model Evaluation ===")
    print(json.dumps(results, indent=4))


default_args = {
    "owner": "ml-pipeline",
    "retries": 1,
}


with DAG(
    dag_id="ml_training_pipeline",
    description="End-to-end ML pipeline using pandas and sklearn",
    start_date=datetime(2024, 1, 1),
    schedule_interval=None,
    catchup=False,
    default_args=default_args,
    tags=["ml", "pandas", "sklearn"],
) as dag:

    load_task = PythonOperator(
        task_id="load_dataset",
        python_callable=load_dataset,
    )

    clean_task = PythonOperator(
        task_id="clean_dataset",
        python_callable=clean_dataset,
    )

    train_task = PythonOperator(
        task_id="train_model",
        python_callable=train_model,
    )

    evaluate_task = PythonOperator(
        task_id="evaluate_and_export",
        python_callable=evaluate_and_export,
    )

    load_task >> clean_task >> train_task >> evaluate_task  # type: ignore
