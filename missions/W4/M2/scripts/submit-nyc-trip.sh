#!/bin/bash

MASTER_URL="spark://spark-master:7077"
SPARK_APP="/opt/spark-apps/nyc_trip_analysis.py"

echo "🚕 Submitting NYC Trip Analysis job..."
docker exec -it spark-master /opt/spark/bin/spark-submit --master $MASTER_URL $SPARK_APP

echo "📄 Summary Output:"
docker exec -it spark-master cat /opt/spark-data/output/summary.txt

echo "📈 Hourly trip distribution saved to CSV"
