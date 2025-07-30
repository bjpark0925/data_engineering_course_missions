#!/bin/bash

MASTER_URL="spark://spark-master:7077"
SPARK_APP="/opt/spark-apps/preprocess_taxi_data.py"

echo "🚀 Submitting preprocessing job to Spark..."
docker exec -it spark-master /opt/spark/bin/spark-submit --master $MASTER_URL $SPARK_APP

echo "📂 Previewing cleaned data (head):"
docker exec -it spark-master bash -c "head -n 10 /opt/spark-data/input/processed/yellow_tripdata_2025-06.cleaned.csv/part-*.csv"

echo "✅ Done."
