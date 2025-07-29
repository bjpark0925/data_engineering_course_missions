#!/bin/bash

SPARK_HOME=/opt/spark
SPARK_WORKLOAD=${SPARK_WORKLOAD:-master}
SPARK_MASTER_URL=${SPARK_MASTER_URL:-spark://spark-master:7077}

echo ">> SPARK_WORKLOAD: $SPARK_WORKLOAD"
echo ">> SPARK_MASTER_URL: $SPARK_MASTER_URL"

if [ "$SPARK_WORKLOAD" == "master" ]; then
  echo ">> Starting Spark Master..."
  $SPARK_HOME/sbin/start-master.sh
elif [ "$SPARK_WORKLOAD" == "worker" ]; then
  echo ">> Starting Spark Worker connecting to $SPARK_MASTER_URL ..."
  $SPARK_HOME/sbin/start-worker.sh "$SPARK_MASTER_URL"
else
  echo ">> Unknown SPARK_WORKLOAD: $SPARK_WORKLOAD"
  exit 1
fi

# 컨테이너가 종료되지 않도록 유지
tail -f /dev/null
