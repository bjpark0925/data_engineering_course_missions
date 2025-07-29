#!/bin/bash

# 제출할 Spark 마스터 주소 (docker-compose hostname 기준)
MASTER_URL="spark://spark-master:7077"

# 제출할 예제 파일 경로 (컨테이너 내 위치 기준)
SPARK_APP="/opt/spark-apps/estimate_pi_save.py"

echo "🚀 Submitting Spark Pi estimation job..."
docker exec -it spark-master /opt/spark/bin/spark-submit --master $MASTER_URL $SPARK_APP

echo "📂 Fetching CSV output from container..."
docker exec -it spark-master bash -c "cat /opt/spark-data/output/part-*.csv"

echo "✅ Done."