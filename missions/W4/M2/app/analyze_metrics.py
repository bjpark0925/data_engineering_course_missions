from pyspark.sql import SparkSession
from pyspark.sql.functions import col, avg, count, rank
from pyspark.sql.window import Window

# ✅ Spark 세션 생성
spark = SparkSession.builder.appName("Analyze_Taxi_Metrics").getOrCreate()

# ✅ 분석할 데이터 경로 및 이름 설정
configurations = [
    ("manhattan", "2025-01"),
    ("manhattan", "2025-06"),
    ("whole", "2025-01"),
    ("whole", "2025-06")
]

for region, month in configurations:
    input_path = f"/opt/spark-data/input/advanced/{region}/{month}/yellow_tripdata_weekday.csv"
    output_dir = f"/opt/spark-data/output/{region}/{month}/"

    # ✅ 데이터 로드
    df = spark.read.option("header", True).csv(input_path, inferSchema=True)

    # ✅ 전체 평균 거리 및 시간 계산
    avg_metrics = df.select(
        avg("trip_distance").alias("평균 운행 거리 (마일)"),
        avg("trip_duration_min").alias("평균 운행 시간 (분)")
    )
    avg_metrics.write.mode("overwrite").option("header", True).csv(output_dir + "avg_dist_time.csv")

    # ✅ 요일별 평균 거리/시간 계산
    weekday_avg = df.groupBy("weekday").agg(
        avg("trip_duration_min").alias("평균 운행 시간 (분)"),
        avg("trip_distance").alias("평균 운행 거리 (마일)")
    )

    # ✅ 순위 계산 (높을수록 시간/거리 긴 것)
    window_spec = Window.orderBy(col("평균 운행 시간 (분)").desc())
    weekday_avg = weekday_avg.withColumn("운행 시간 순위", rank().over(window_spec))

    window_spec2 = Window.orderBy(col("평균 운행 거리 (마일)").desc())
    weekday_avg = weekday_avg.withColumn("운행 거리 순위", rank().over(window_spec2))

    # 종합 순위 계산 (합산 후 rank)
    weekday_avg = weekday_avg.withColumn("종합 순위", rank().over(
        Window.orderBy((col("운행 시간 순위") + col("운행 거리 순위")).asc())
    ))

    weekday_avg.write.mode("overwrite").option("header", True).csv(output_dir + "weekday_avg_dist_time.csv")

    # ✅ 시간대별 출발 건수
    hourly = df.groupBy("hour").agg(count("*").alias("trip_count")) \
               .orderBy(col("trip_count").desc())
    hourly.write.mode("overwrite").option("header", True).csv(output_dir + "hourly_trip_counts.csv")

    # ✅ 요일 + 시간대별 출발 건수
    weekday_hourly = df.groupBy("weekday", "hour").agg(count("*").alias("trip_count"))
    weekday_hourly.write.mode("overwrite").option("header", True).csv(output_dir + "weekday_hourly_trip_counts.csv")

    print(f"✅ 분석 완료: {region} {month}")

spark.stop()
