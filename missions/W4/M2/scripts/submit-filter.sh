#!/bin/bash

MASTER_URL="spark://spark-master:7077"

# ▶️ 맨해튼 지역 필터링
echo "🚕 Submitting Manhattan filtering job to Spark..."
docker exec -it spark-master /opt/spark/bin/spark-submit \
  --master $MASTER_URL \
  /opt/spark-apps/filter_manhattan.py

echo "📄 Previewing filtered Manhattan weekday/hour data:"
docker exec -it spark-master bash -c \
  "head -n 10 /opt/spark-data/input/advanced/manhattan/2025-06/yellow_tripdata_weekday.csv/part-*.csv"

# ▶️ 전체 지역 필터링
echo "🚖 Submitting Whole City filtering job to Spark..."
docker exec -it spark-master /opt/spark/bin/spark-submit \
  --master $MASTER_URL \
  /opt/spark-apps/filter_whole.py

echo "📄 Previewing filtered Whole City weekday/hour data:"
docker exec -it spark-master bash -c \
  "head -n 10 /opt/spark-data/input/advanced/whole/2025-06/yellow_tripdata_weekday.csv/part-*.csv"

echo "✅ All filtering jobs done."
