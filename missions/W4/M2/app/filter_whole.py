from pyspark.sql import SparkSession
from pyspark.sql.functions import hour, date_format
import os

# ✅ Spark 세션 생성
spark = SparkSession.builder.appName("Filter_Whole_Trips").getOrCreate()

# ✅ 처리할 월 목록
months = ["2025-01", "2025-06"]

for month in months:
    # 경로 설정
    input_path = f"/opt/spark-data/input/processed/{month}/yellow_tripdata_cleaned.csv"
    output_path = f"/opt/spark-data/input/advanced/whole/{month}/yellow_tripdata_weekday.csv"

    # 데이터 로드
    df = spark.read.option("header", True).csv(input_path, inferSchema=True)

    # 요일 및 시간 컬럼 추가
    df = df.withColumn("weekday", date_format("tpep_pickup_datetime", "EEEE")) \
           .withColumn("hour", hour("tpep_pickup_datetime"))

    # 필요한 컬럼만 선택
    df_selected = df.select(
        "tpep_pickup_datetime", "weekday", "hour", "trip_duration_min", "trip_distance", "total_amount"
    )

    # 결과 저장
    df_selected.write.mode("overwrite").option("header", True).csv(output_path)
    print(f"✔ 전체 지역 요일/시간 컬럼 추가 및 저장 완료: {output_path}")

spark.stop()
