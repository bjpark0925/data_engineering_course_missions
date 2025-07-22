#!/bin/bash

# 포맷은 최초 실행 시에만
if [ ! -d "/opt/hadoop_tmp/dfs/name/current" ]; then
  echo "Formatting HDFS NameNode..."
  hdfs namenode -format -force -nonInteractive
fi

# 데몬 실행
echo "Starting HDFS NameNode..."
hdfs --daemon start namenode

echo "Starting HDFS DataNode..."
hdfs --daemon start datanode

# 셸 진입 (컨테이너 실행 후 자동으로 bash 진입)
echo "Hadoop services started. Launching interactive shell..."
exec /bin/bash

