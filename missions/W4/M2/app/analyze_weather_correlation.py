from pyspark.sql import SparkSession
from pyspark.sql.functions import col, to_timestamp, date_format, count

spark = SparkSession.builder.appName("Analyze_Weather_Correlation").getOrCreate()

# 월별 처리 대상
months = ["2025-01", "2025-06"]

for month in months:
    print(f"🔍 Processing month: {month}")
    
    # 경로 설정
    trip_path = f"/opt/spark-data/input/advanced/manhattan/{month}/yellow_tripdata_weekday.csv"
    weather_path = f"/opt/spark-data/input/original/manhattan_weather_{month}.csv"
    output_path = f"/opt/spark-data/output/manhattan/{month}/weather_trip_merged.csv"

    # 🟨 택시 데이터 로드
    trip_df = spark.read.option("header", True).csv(trip_path, inferSchema=True)

    # 시 단위 datetime 라운딩
    trip_df = trip_df.withColumn("pickup_dt", to_timestamp("tpep_pickup_datetime"))
    trip_df = trip_df.withColumn("datetime_rounded", date_format("pickup_dt", "yyyy-MM-dd HH:00:00"))

    # 시간대별 trip count 집계
    trip_hourly = trip_df.groupBy("datetime_rounded").agg(count("*").alias("trip_count"))

    # 🟦 날씨 데이터 로드
    weather_df = spark.read.option("header", True).csv(weather_path, inferSchema=True)
    weather_df = weather_df.withColumn("datetime", to_timestamp("datetime"))
    weather_df = weather_df.withColumn("temp_c", (col("temp") - 32) * 5 / 9)
    weather_df = weather_df.withColumn("datetime_rounded", date_format("datetime", "yyyy-MM-dd HH:00:00"))
    weather_df = weather_df.select("datetime_rounded", "temp_c", "precip", "humidity")

    # 🟩 조인
    joined_df = trip_hourly.join(weather_df, on="datetime_rounded", how="inner")

    # 🟪 저장
    joined_df.write.mode("overwrite").option("header", True).csv(output_path)
