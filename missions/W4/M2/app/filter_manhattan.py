from pyspark.sql import SparkSession
from pyspark.sql.functions import col, hour, date_format

# ✅ Spark 세션 생성
spark = SparkSession.builder.appName("Filter_Manhattan_Trips").getOrCreate()

# ✅ 경로 설정
cleaned_csv_path = "/opt/spark-data/input/processed/yellow_tripdata_2025-06.cleaned.csv"
zone_lookup_path = "/opt/spark-data/input/original/taxi_zone_lookup.csv"
output_path = "/opt/spark-data/input/advanced/yellow_tripdata_2025-06.manhattan.weekday.csv"

# ✅ 전처리된 데이터 로드
df = spark.read.option("header", True).csv(cleaned_csv_path, inferSchema=True)

# ✅ Zone 데이터 로드 및 맨해튼 LocationID 추출
zones = spark.read.option("header", True).csv(zone_lookup_path)
manhattan_ids = [row["LocationID"] for row in zones.filter(col("Borough") == "Manhattan").collect()]

# ✅ 맨해튼 승하차 필터링
df_manhattan = df.filter(
    col("PULocationID").isin(manhattan_ids) &
    col("DOLocationID").isin(manhattan_ids)
)

# ✅ 요일 및 시간 컬럼 추가
df_manhattan = df_manhattan.withColumn("weekday", date_format("tpep_pickup_datetime", "EEEE")) \
                           .withColumn("hour", hour("tpep_pickup_datetime"))

# ✅ 필요한 컬럼만 선택
df_filtered = df_manhattan.select(
    "tpep_pickup_datetime", "weekday", "hour", "trip_duration_min", "trip_distance", "total_amount"
)

# ✅ CSV로 저장
df_filtered.write.mode("overwrite").option("header", True).csv(output_path)

print(f"✔ 맨해튼 필터링 및 요일/시간 추가 완료: {output_path}")
spark.stop()
