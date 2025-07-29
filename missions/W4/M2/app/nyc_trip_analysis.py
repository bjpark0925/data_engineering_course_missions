from pyspark.sql import SparkSession
from pyspark.sql.functions import col, hour, avg
import os

spark = SparkSession.builder \
    .appName("NYC TLC Trip Analysis") \
    .getOrCreate()

# Load data
df = spark.read.parquet("/opt/spark-data/input/yellow_tripdata_2025-06.parquet")

# Data Cleaning
df_clean = df.filter(
    (col("trip_distance") > 0) &
    (col("tpep_pickup_datetime").isNotNull()) &
    (col("tpep_dropoff_datetime").isNotNull())
)

# Convert duration
df_transformed = df_clean.withColumn(
    "trip_duration",
    (col("tpep_dropoff_datetime").cast("long") - col("tpep_pickup_datetime").cast("long")) / 60
).filter(col("trip_duration") > 0)

# Metrics
avg_duration = df_transformed.agg(avg("trip_duration")).collect()[0][0]
avg_distance = df_transformed.agg(avg("trip_distance")).collect()[0][0]

# Peak hours
df_by_hour = df_transformed.withColumn("hour", hour("tpep_pickup_datetime")) \
    .groupBy("hour").count().orderBy("hour")

df_by_hour.coalesce(1).write.csv("/opt/spark-data/output/hour_distribution", header=True)

# Save metrics
with open("/opt/spark-data/output/summary.txt", "w") as f:
    f.write(f"Average Duration (min): {avg_duration:.2f}\n")
    f.write(f"Average Distance (mi): {avg_distance:.2f}\n")

spark.stop()
