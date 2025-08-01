#!/bin/bash

MASTER_URL="spark://spark-master:7077"
SPARK_APP="/opt/spark-apps/preprocess_taxi_data.py"

echo "🚀 Submitting preprocessing job to Spark..."
docker exec -it spark-master /opt/spark/bin/spark-submit --master $MASTER_URL $SPARK_APP

echo "📂 Previewing cleaned data (2025-01 and 2025-06):"
docker exec -it spark-master bash -c "head -n 5 /opt/spark-data/input/processed/2025-01/yellow_tripdata_cleaned.csv/part-*.csv"
docker exec -it spark-master bash -c "head -n 5 /opt/spark-data/input/processed/2025-06/yellow_tripdata_cleaned.csv/part-*.csv"

echo "✅ Done."
