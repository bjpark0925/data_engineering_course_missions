#!/bin/bash

MASTER_URL="spark://spark-master:7077"
SPARK_APP="/opt/spark-apps/analyze_metrics.py"

echo "📊 Submitting metric analysis job to Spark..."
docker exec -it spark-master /opt/spark/bin/spark-submit --master $MASTER_URL $SPARK_APP

# 결과 미리보기 (예: 맨해튼 2025-06)
echo "📄 Previewing Manhattan 2025-06 average metrics:"
docker exec -it spark-master bash -c "head -n 5 /opt/spark-data/output/manhattan/2025-06/avg_dist_time.csv/part-*.csv"

echo "📄 Previewing Whole 2025-06 hourly trip count:"
docker exec -it spark-master bash -c "head -n 5 /opt/spark-data/output/whole/2025-06/hourly_trip_counts.csv/part-*.csv"

echo "✅ Done."
