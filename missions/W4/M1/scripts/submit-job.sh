#!/bin/bash

# 제출할 Spark 마스터 주소 (docker-compose hostname 기준)
MASTER_URL="spark://spark-master:7077"

# 제출할 예제 파일 경로 (컨테이너 내 위치 기준)
SPARK_APP="/opt/spark/examples/src/main/python/pi.py"

# 실행할 파티클 개수 (예: 10)
NUM_SAMPLES=10

echo "📡 Submitting Spark job to $MASTER_URL..."
docker exec -it spark-master /opt/spark/bin/spark-submit --master $MASTER_URL $SPARK_APP $NUM_SAMPLES

echo ""
echo "📊 Checking Spark Web UI for results: http://localhost:8080"
echo "✅ Job submission complete."