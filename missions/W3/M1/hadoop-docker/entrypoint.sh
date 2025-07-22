#!/bin/bash

# SSH 데몬 실행
echo "Starting sshd..."
service ssh start

# 포맷은 최초 실행 시에만
if [ ! -d "/opt/hadoop_tmp/dfs/name/current" ]; then
  echo "Formatting HDFS NameNode..."
  hdfs namenode -format -force -nonInteractive
fi

# start-dfs.sh로 데몬 통합 실행
echo "Starting HDFS with start-dfs.sh..."
$HADOOP_HOME/sbin/start-dfs.sh

# 셸 진입
echo "Hadoop services started. Launching interactive shell..."
exec /bin/bash
