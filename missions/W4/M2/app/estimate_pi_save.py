from pyspark.sql import SparkSession
import random
import os

# -------------------------------------------
# 🎯 1. Spark 세션 생성
# -------------------------------------------
spark = SparkSession.builder \
    .appName("EstimatePiSave") \
    .getOrCreate()

# -------------------------------------------
# 🎲 2. 샘플 수 및 파티션 수 설정
# -------------------------------------------
n = 100000  # 총 샘플 수
partitions = 2  # 파티션 수

# -------------------------------------------
# 🎯 3. 무작위 점이 원 안에 있는지 여부 판단 함수
# - 반환값: 원 안이면 1, 아니면 0
# -------------------------------------------
def is_inside(_):
    x, y = random.random(), random.random()
    return 1 if x * x + y * y < 1 else 0

# -------------------------------------------
# 🧵 4. RDD 생성 후 map → reduce로 π 추정
# -------------------------------------------
count = spark.sparkContext.parallelize(range(0, n), partitions) \
    .map(is_inside) \
    .reduce(lambda a, b: a + b)

pi_estimate = 4.0 * count / n

# -------------------------------------------
# 📝 5. 결과 출력 및 저장
# -------------------------------------------
print(f"✅ Estimated Pi: {pi_estimate:.6f}")

# 결과를 Spark DataFrame으로 만들고 CSV로 저장
result_df = spark.createDataFrame([(n, count, pi_estimate)], ["samples", "inside_circle", "pi_estimate"])

output_path = "/opt/spark-data/output/pi_result.csv"

# 기존 파일이 있으면 삭제
if os.path.exists(output_path):
    os.remove(output_path)

result_df.coalesce(1).write.mode("overwrite").option("header", "true").csv("/opt/spark-data/output")

# -------------------------------------------
# 🛑 6. Spark 세션 종료
# -------------------------------------------
spark.stop()
