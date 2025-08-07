from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, IntegerType, StringType, DoubleType
from pyspark.sql.functions import col, to_date, to_timestamp, unix_timestamp, count, avg, sum as spark_sum
import time

# 경로 설정
INPUT_TAXI_PATH = "/opt/spark-data/input/yellow_tripdata_2025-06.parquet"
INPUT_WEATHER_PATH = "/opt/spark-data/input/manhattan_weather_2025-06.csv"
INPUT_ZONE_PATH = "/opt/spark-data/input/taxi_zone_lookup.csv"
PROCESSED_PATH = "/opt/spark-data/processed/yellow_tripdata_2025-06.cleaned.csv"
OUTPUT_PATH = "/opt/spark-data/output/analysis_results_2025-06"

# Spark 세션 생성
spark = SparkSession.builder.appName("W5M2 DataFrame Analysis").getOrCreate()

# 1. 택시 데이터 로드 및 전처리
df_taxi = spark.read.parquet(INPUT_TAXI_PATH)

cleaned = (
    df_taxi
    .filter((col("trip_distance") > 0) & (col("fare_amount") > 0) & (col("total_amount") > 0))
    .filter((col("passenger_count") > 0) & (col("passenger_count") <= 6))
    .filter((col("PULocationID").between(1, 265)) & (col("DOLocationID").between(1, 265)))
    .dropna(subset=["tpep_pickup_datetime", "tpep_dropoff_datetime", "passenger_count", "trip_distance"])
    .withColumn("trip_duration_min",
                (unix_timestamp("tpep_dropoff_datetime") - unix_timestamp("tpep_pickup_datetime")) / 60)
    .filter(col("trip_duration_min") > 0)
    .withColumn("pickup_date", to_date("tpep_pickup_datetime"))
    .cache()
)

# 전처리된 데이터 저장
cleaned.write.mode("overwrite").csv(PROCESSED_PATH, header=True)
print(f"✅ 전처리 완료: {PROCESSED_PATH}")

# 2. 맨해튼 LocationID 필터링
zone_schema = StructType([
    StructField("LocationID", StringType(), True),
    StructField("Borough", StringType(), True),
    StructField("Zone", StringType(), True),
    StructField("service_zone", StringType(), True),
])
df_zone = spark.read.option("header", True).schema(zone_schema).csv(INPUT_ZONE_PATH)

manhattan_ids = (
    df_zone.filter(col("Borough") == "Manhattan")
           .select(col("LocationID").cast("int"))
           .rdd.flatMap(lambda x: x)
           .collect()
)

filtered = cleaned.filter(col("PULocationID").isin(manhattan_ids)).cache()

# 3. 날씨 데이터 로드 및 전처리
weather_schema = StructType([
    StructField("name", StringType(), True),
    StructField("datetime", StringType(), True),
    StructField("temp", DoubleType(), True),
    StructField("feelslike", DoubleType(), True),
    StructField("dew", DoubleType(), True),
    StructField("humidity", DoubleType(), True),
    StructField("precip", DoubleType(), True),
    # 필요한 필드만 정의 (나머지는 생략 가능)
])
df_weather = spark.read.option("header", True).schema(weather_schema).csv(INPUT_WEATHER_PATH)

weather = (
    df_weather
    .withColumn("timestamp", to_timestamp("datetime"))  # '2025-06-01T00:00:00' 대응
    .withColumn("date", to_date("timestamp"))           # 날짜만 추출
    .dropna(subset=["date"])
    .withColumn("temp_c", ((col("temp") - 32) * 5 / 9))
    .select("date", "temp_c", "precip", "humidity")
)

# 4. 날씨 조인 및 집계
joined = filtered.join(weather, filtered.pickup_date == weather.date, how="left")

agg = (
    joined.groupBy("pickup_date")
          .agg(
              count("*").alias("trip_count"),
              avg("trip_distance").alias("avg_distance"),
              spark_sum("total_amount").alias("total_revenue"),
              avg("temp_c").alias("avg_temp_c"),
              avg("precip").alias("avg_precip"),
              avg("humidity").alias("avg_humidity")
          )
          .orderBy("pickup_date")
)

print("📦 collect() 실행 전 - Lazy Evaluation 상태입니다")

# 5. 결과 저장 및 샘플 출력
agg.write.mode("overwrite").csv(OUTPUT_PATH, header=True)
print(f"✅ 분석 결과 저장 완료: {OUTPUT_PATH}")

# DAG 시각화를 위해 대기
print("⏳ Spark UI에서 DAG를 확인하세요 (http://localhost:4040)")
time.sleep(60)  # 60초 동안 대기 (필요 시 더 늘릴 수 있음)

print("🔍 결과 샘플:")
print(agg.limit(5).collect())

spark.stop()
