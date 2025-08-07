#!/bin/bash
set -e

echo "🚀 Submitting Spark analysis job..."

docker exec -it spark-master spark-submit \
  --master spark://spark-master:7077 \
  --deploy-mode client \
  /opt/spark-apps/analysis_dataframe.py

echo "✅ Analysis job completed."
