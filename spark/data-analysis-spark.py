from pyspark.sql import SparkSession
from pyspark.sql.functions import col
from sklearn.datasets import fetch_california_housing
import json

# =========================
# 1. Initialize Spark
# =========================
spark = SparkSession.builder \
    .appName("California Housing ML Pipeline") \
    .master("spark://spark-master:7077") \
    .getOrCreate()

# =========================
# 2. Load dataset (sklearn)
# =========================
dataset = fetch_california_housing(as_frame=True)
pdf = dataset.frame  # type: ignore

# Convert to Spark DataFrame
df = spark.createDataFrame(pdf)

# =========================
# 3. Clean dataset
# =========================
# Remove null values
df_clean = df.dropna()

# =========================
# 4. Train "model" (Spark ML)
# =========================
from pyspark.ml.feature import VectorAssembler
from pyspark.ml.regression import LinearRegression
from pyspark.ml.evaluation import RegressionEvaluator

# Split features and target
feature_cols = [c for c in df_clean.columns if c != "MedHouseVal"]

assembler = VectorAssembler(
    inputCols=feature_cols,
    outputCol="features"
)

df_features = assembler.transform(df_clean).select("features", col("MedHouseVal").alias("label"))

# Train/test split
train_df, test_df = df_features.randomSplit([0.8, 0.2], seed=42)

# Train model
lr = LinearRegression()
model = lr.fit(train_df)

# =========================
# 5. Evaluate
# =========================
predictions = model.transform(test_df)

evaluator_rmse = RegressionEvaluator(
    labelCol="label",
    predictionCol="prediction",
    metricName="rmse"
)

evaluator_r2 = RegressionEvaluator(
    labelCol="label",
    predictionCol="prediction",
    metricName="r2"
)

rmse = evaluator_rmse.evaluate(predictions)
r2 = evaluator_r2.evaluate(predictions)

# =========================
# 6. Save results
# =========================
result = {
    "rmse": float(round(rmse, 4)),
    "r2_score": float(round(r2, 4))
}

OUTPUT_PATH = "/opt/airflow/data/spark-metrics.json"

with open(OUTPUT_PATH, "w") as f:
    json.dump(result, f, indent=4)

print("=== Spark ML Result ===")
print(json.dumps(result, indent=4))

# Stop Spark
spark.stop()