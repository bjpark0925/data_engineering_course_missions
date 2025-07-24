#!/bin/bash

# SSH 데몬 시작
echo "[BOOT] Starting ssh..."
service ssh start

# 최초 실행 시 HDFS 포맷 (마스터에서만 실행됨)
if [ ! -d "/opt/hadoop_tmp/dfs/name/current" ]; then
  echo "[BOOT] Formatting HDFS namenode..."
  hdfs namenode -format -force
fi

# Hadoop 데몬 시작
echo "[BOOT] Starting HDFS..."
#$HADOOP_HOME/sbin/start-dfs.sh
start-dfs.sh

echo "[BOOT] Starting YARN..."
#$HADOOP_HOME/sbin/start-yarn.sh
start-yarn.sh

# 셸 진입
#echo "Hadoop services started. Launching interactive shell..."
#exec /bin/bash

# 컨테이너 종료 방지용 대기
tail -f /dev/null
