#!/bin/bash

echo "🔄 Restarting all Hadoop services..."

# 환경 변수 (명시적 지정)
export JAVA_HOME=/usr/lib/jvm/java-11-openjdk-arm64
export HADOOP_HOME=/opt/hadoop
export PATH=$PATH:$HADOOP_HOME/bin:$HADOOP_HOME/sbin

# 1. 모든 데몬 종료
echo "[STOP] Stopping Hadoop services..."
$HADOOP_HOME/bin/hdfs --daemon stop namenode
$HADOOP_HOME/bin/yarn --daemon stop resourcemanager
$HADOOP_HOME/bin/yarn --daemon stop nodemanager
pkill -f historyserver

# 2. 잠깐 대기
sleep 2

# 3. 디렉토리 권한 재확인
mkdir -p /opt/hadoop_tmp/dfs/name /opt/hadoop_tmp/dfs/data /hadoop/tmp
chown -R root:root /opt/hadoop_tmp /hadoop/tmp

# 4. 모든 데몬 시작
echo "[START] Starting HDFS..."
$HADOOP_HOME/bin/hdfs --daemon start namenode

echo "[START] Starting YARN..."
$HADOOP_HOME/bin/yarn --daemon start resourcemanager
$HADOOP_HOME/bin/yarn --daemon start nodemanager

echo "[START] Starting JobHistory Server..."
$HADOOP_HOME/bin/mapred --daemon start historyserver

# 5. 상태 확인
echo "[CHECK] jps:"
jps

echo "✅ Hadoop services restarted."
