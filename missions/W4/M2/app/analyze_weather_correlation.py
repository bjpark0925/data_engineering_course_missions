from pyspark.sql import SparkSession
from pyspark.sql.functions import col, to_timestamp, date_format, count

# Spark 세션 생성
spark = SparkSession.builder.appName("Analyze_Weather_Correlation").getOrCreate()

# 경로 설정
trip_path = "/opt/spark-data/input/advanced/yellow_tripdata_2025-06.manhattan.weekday.csv"
weather_path = "/opt/spark-data/input/original/manhattan_weather_2025-06.csv"
output_path = "/opt/spark-data/output/weather_trip_merged.csv"

# 🟨 1. 택시 데이터 로드
trip_df = spark.read.option("header", True).csv(trip_path, inferSchema=True)

# pickup timestamp 정제 및 시 단위로 라운딩
trip_df = trip_df.withColumn("pickup_dt", to_timestamp("tpep_pickup_datetime"))
trip_df = trip_df.withColumn("datetime_rounded", date_format("pickup_dt", "yyyy-MM-dd HH:00:00"))

# 시 단위 출발 건수 집계
trip_hourly = trip_df.groupBy("datetime_rounded").agg(count("*").alias("trip_count"))

# 🟦 2. 날씨 데이터 로드 및 정제
weather_df = spark.read.option("header", True).csv(weather_path, inferSchema=True)
weather_df = weather_df.withColumn("datetime", to_timestamp("datetime"))

# 화씨 → 섭씨 변환 및 시 단위 라운딩
weather_df = weather_df.withColumn("temp_c", (col("temp") - 32) * 5 / 9)
weather_df = weather_df.withColumn("datetime_rounded", date_format("datetime", "yyyy-MM-dd HH:00:00"))

# 필요한 컬럼 선택
weather_df = weather_df.select("datetime_rounded", "temp_c", "precip", "humidity")

# 🟩 3. 시 단위 기준으로 조인
joined_df = trip_hourly.join(weather_df, on="datetime_rounded", how="inner")

# 🟪 4. 결과 저장
joined_df.write.mode("overwrite").option("header", True).csv(output_path)
