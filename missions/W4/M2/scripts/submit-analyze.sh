#!/bin/bash

MASTER_URL="spark://spark-master:7077"
SPARK_APP="/opt/spark-apps/analyze_metrics.py"

echo "📊 Submitting metric analysis job to Spark..."
docker exec -it spark-master /opt/spark/bin/spark-submit --master $MASTER_URL $SPARK_APP

echo "📄 Previewing average metrics:"
docker exec -it spark-master bash -c "head -n 5 /opt/spark-data/output/avg_dist_time.csv/part-*.csv"

echo "📅 Previewing weekday averages:"
docker exec -it spark-master bash -c "head -n 5 /opt/spark-data/output/weekday_avg_dist_time.csv/part-*.csv"

echo "🕐 Previewing top hourly trip counts:"
docker exec -it spark-master bash -c "head -n 5 /opt/spark-data/output/hourly_trip_counts.csv/part-*.csv"

echo "✅ Done."
