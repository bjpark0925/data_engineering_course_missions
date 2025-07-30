#!/bin/bash

MASTER_URL="spark://spark-master:7077"
SPARK_APP="/opt/spark-apps/filter_manhattan.py"

echo "🚕 Submitting Manhattan filtering job to Spark..."
docker exec -it spark-master /opt/spark/bin/spark-submit --master $MASTER_URL $SPARK_APP

echo "📄 Previewing filtered Manhattan weekday/hour data:"
docker exec -it spark-master bash -c "head -n 10 /opt/spark-data/input/advanced/yellow_tripdata_2025-06.manhattan.weekday.csv/part-*.csv"

echo "✅ Done."
