#!/bin/bash

APP_PATH="/opt/spark-apps/preprocess.py"

echo "🧼 Submitting Pandas preprocessing job inside spark-master..."
docker exec -it spark-master python3 $APP_PATH

if [ $? -ne 0 ]; then
  echo "❌ Preprocessing failed. Please check your logs."
  exit 1
fi

echo "📁 Cleaned Parquet saved at: /opt/spark-data/processed/yellow_tripdata_2025-06.cleaned.parquet"
echo "✅ Preprocessing complete."
