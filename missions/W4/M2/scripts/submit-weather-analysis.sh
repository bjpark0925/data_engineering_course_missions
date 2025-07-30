#!/bin/bash

MASTER_URL="spark://spark-master:7077"
SPARK_APP="/opt/spark-apps/analyze_weather_correlation.py"

echo "🌦 Submitting weather correlation analysis job to Spark..."
docker exec -it spark-master /opt/spark/bin/spark-submit --master $MASTER_URL $SPARK_APP

echo "📄 Result Preview:"
docker exec -it spark-master bash -c "cat /opt/spark-data/output/weather_trip_correlation.csv/part-*.csv"

echo "✅ Done."
