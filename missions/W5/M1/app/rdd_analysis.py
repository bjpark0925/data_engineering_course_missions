from pyspark import SparkConf, SparkContext
from pyspark.sql import SparkSession
from datetime import datetime
import os

# 절대 경로 설정 (컨테이너 기준)
INPUT_PATH = "/opt/spark-data/processed/yellow_tripdata_2025-06.cleaned.parquet"
OUTPUT_DAILY_PATH = "/opt/spark-data/output/daily_summary_2025-06.csv"
OUTPUT_METRICS_PATH = "/opt/spark-data/output/overall_metrics.txt"
OUTPUT_DEBUG_PATH = "/opt/spark-data/output/debug_rdd_output"

def main():
    print("🚀 Spark RDD 분석 시작")

    # Spark 환경 설정
    conf = SparkConf().setAppName("RDD Analysis - NYC Taxi").setMaster("spark://spark-master:7077")
    sc = SparkContext(conf=conf)
    spark = SparkSession(sc)

    # 데이터 로드 및 RDD 변환
    df = spark.read.parquet(INPUT_PATH)
    rdd = df.rdd

    # 필요한 컬럼만 추출: (fare_amount, trip_distance, pickup_date)
    rdd_selected = (
        rdd.map(lambda row: (
            float(row["fare_amount"]),
            float(row["trip_distance"]),
            row["tpep_pickup_datetime"].date() if row["tpep_pickup_datetime"] else None
        ))
        .filter(lambda x: x[2] is not None)
    )

    # ✅ DAG 유도를 위한 저장 (불필요하면 주석처리 가능)
    rdd_selected.map(lambda x: f"{x[0]},{x[1]},{x[2]}") \
                 .saveAsTextFile(OUTPUT_DEBUG_PATH)

    # 전체 지표 계산
    total_trips = rdd_selected.count()
    total_revenue = rdd_selected.map(lambda x: x[0]).sum()
    avg_distance = rdd_selected.map(lambda x: x[1]).mean()

    print("📊 전체 지표")
    print(f"🚕 총 운행 건수: {total_trips:,}건")
    print(f"💰 총 수익: ${total_revenue:,.2f}")
    print(f"📏 평균 운행 거리: {avg_distance:.2f} miles")

    # 결과 텍스트 저장
    os.makedirs(os.path.dirname(OUTPUT_METRICS_PATH), exist_ok=True)
    with open(OUTPUT_METRICS_PATH, "w") as f:
        f.write(f"총 운행 건수: {total_trips:,}건\n")
        f.write(f"총 수익: ${total_revenue:,.2f}\n")
        f.write(f"평균 운행 거리: {avg_distance:.2f} miles\n")

    # 날짜별 집계: (date, (1 trip, fare_amount))
    daily_summary = (
        rdd_selected
        .map(lambda x: (x[2], (1, x[0])))  # (date, (1, fare))
        .reduceByKey(lambda a, b: (a[0] + b[0], a[1] + b[1]))  # 합산
        .sortByKey()
        .collect()
    )

    # 날짜별 결과 저장
    os.makedirs(os.path.dirname(OUTPUT_DAILY_PATH), exist_ok=True)
    with open(OUTPUT_DAILY_PATH, "w") as f:
        f.write("date,daily_trip_count,daily_total_revenue\n")
        for date, (count, revenue) in daily_summary:
            f.write(f"{date},{count},{revenue:.2f}\n")

    print(f"\n📁 날짜별 요약 저장 완료: {OUTPUT_DAILY_PATH}")
    print("✅ RDD 분석 완료")

    sc.stop()

if __name__ == "__main__":
    main()