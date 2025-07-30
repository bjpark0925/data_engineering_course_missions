from pyspark.sql import SparkSession
from pyspark.sql.functions import col, to_timestamp, hour, date_format, count
from pyspark.sql.functions import trunc

spark = SparkSession.builder.appName("Analyze_Weather_Correlation").getOrCreate()

# 경로 설정
trip_path = "/opt/spark-data/input/advanced/yellow_tripdata_2025-06.manhattan.weekday.csv"
weather_path = "/opt/spark-data/input/original/manhattan_weather_2025-06.csv"
output_path = "/opt/spark-data/output/weather_trip_correlation.csv"

# 🟨 1. 택시 데이터 로드 (여러 part-*.csv 자동 처리)
trip_df = spark.read.option("header", True).csv(trip_path, inferSchema=True)

# datetime 컬럼 정제
trip_df = trip_df.withColumn("pickup_dt", to_timestamp("tpep_pickup_datetime"))
trip_df = trip_df.withColumn("datetime_rounded", date_format("pickup_dt", "yyyy-MM-dd HH:00:00"))

# 그룹핑하여 시간당 trip count 생성
trip_hourly = trip_df.groupBy("datetime_rounded").agg(count("*").alias("trip_count"))

# 🟦 2. 날씨 데이터 로드
weather_df = spark.read.option("header", True).csv(weather_path, inferSchema=True)
weather_df = weather_df.withColumn("datetime", to_timestamp("datetime"))

# 화씨 → 섭씨
weather_df = weather_df.withColumn("temp_c", (col("temp") - 32) * 5 / 9)
weather_df = weather_df.withColumn("datetime_rounded", date_format("datetime", "yyyy-MM-dd HH:00:00"))

# 필요한 컬럼만 추출
weather_df = weather_df.select("datetime_rounded", "temp_c", "precip", "humidity")

# 🟩 3. 조인
joined_df = trip_hourly.join(weather_df, on="datetime_rounded", how="inner")

# 상관계수 계산
corr_temp = joined_df.stat.corr("trip_count", "temp_c")
corr_precip = joined_df.stat.corr("trip_count", "precip")
corr_humidity = joined_df.stat.corr("trip_count", "humidity")

# 결과 저장용 DF 생성
result_df = spark.createDataFrame([
    ("temp_c", corr_temp),
    ("precip", corr_precip),
    ("humidity", corr_humidity)
], ["feature", "correlation"])

result_df.write.mode("overwrite").option("header", True).csv(output_path)

print("✅ 날씨-수요 상관계수 계산 및 저장 완료.")
spark.stop()
