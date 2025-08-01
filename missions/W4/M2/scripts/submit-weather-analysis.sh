#!/bin/bash

MASTER_URL="spark://spark-master:7077"
SPARK_APP="/opt/spark-apps/analyze_weather_correlation.py"

echo "🌦 Submitting weather correlation analysis job to Spark..."
docker exec -it spark-master /opt/spark/bin/spark-submit --master $MASTER_URL $SPARK_APP

echo "✅ Done. Check output in /data/output/manhattan/{2025-01,2025-06}/weather_trip_merged.csv"
