#!/bin/bash

MASTER_URL="spark://spark-master:7077"
SPARK_APP="/opt/spark-apps/rdd_analysis.py"

echo "🚀 Submitting Spark RDD analysis job to Spark cluster..."
docker exec -it spark-master /opt/spark/bin/spark-submit --master $MASTER_URL $SPARK_APP

if [ $? -ne 0 ]; then
  echo "❌ RDD analysis failed. Please check your logs."
  exit 1
fi

echo "📂 Previewing overall metrics:"
docker exec -it spark-master bash -c "cat /opt/spark-data/output/overall_metrics.txt"
echo ""

echo "📂 Previewing daily summary (first 5 lines):"
docker exec -it spark-master bash -c "head -n 5 /opt/spark-data/output/daily_summary_2025-06.csv"
echo ""

echo "✅ RDD analysis complete."
