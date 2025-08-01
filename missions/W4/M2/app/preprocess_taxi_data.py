from pyspark.sql import SparkSession
from pyspark.sql.functions import col, unix_timestamp
import os

# ✅ Spark 세션 생성
spark = SparkSession.builder.appName("Preprocess_Taxi_Data").getOrCreate()

# ✅ 처리할 월 리스트
months = ["2025-01", "2025-06"]

for month in months:
    print(f"📦 Processing {month}...")

    # 경로 설정
    input_path = f"/opt/spark-data/input/original/yellow_tripdata_{month}.parquet"
    output_path = f"/opt/spark-data/input/processed/{month}/yellow_tripdata_cleaned.csv"

    # 데이터 로드
    df = spark.read.parquet(input_path)

    # LocationID 범위 (1~265)
    valid_location = (col("PULocationID").between(1, 265)) & (col("DOLocationID").between(1, 265))

    # trip_duration 계산
    df = df.withColumn("tpep_pickup_datetime", col("tpep_pickup_datetime").cast("timestamp"))
    df = df.withColumn("tpep_dropoff_datetime", col("tpep_dropoff_datetime").cast("timestamp"))
    df = df.withColumn("trip_duration_min",
                       (unix_timestamp("tpep_dropoff_datetime") - unix_timestamp("tpep_pickup_datetime")) / 60)

    # 전처리 조건 정의
    clean_conditions = (
        (col("trip_distance") > 0) &
        (col("fare_amount") >= 0) &
        (col("total_amount") >= 0) &
        (col("trip_duration_min") > 0) &
        (col("passenger_count") > 0) &
        valid_location
    )

    # 결측치 제거 대상
    columns_with_nulls = [
        "passenger_count", "RatecodeID", "store_and_fwd_flag",
        "congestion_surcharge", "Airport_fee"
    ]

    # 필터링 및 NA 제거
    df_cleaned = df.filter(clean_conditions).na.drop(subset=columns_with_nulls)

    # 저장
    df_cleaned.write.mode("overwrite").option("header", True).csv(output_path)

    print(f"✔ 전처리 완료: {output_path}")

spark.stop()
