#!/bin/bash

# SSH 데몬 시작
echo "[BOOT] Starting ssh..."
service ssh start

# 환경 변수 명시
export JAVA_HOME=/usr/lib/jvm/java-11-openjdk-arm64
export HADOOP_HOME=/opt/hadoop
export PATH=$PATH:$HADOOP_HOME/bin:$HADOOP_HOME/sbin

# 디렉터리 권한 재확인
mkdir -p /opt/hadoop_tmp/dfs/data
chown -R hadoop:hadoop /opt/hadoop_tmp

# Hadoop 데몬 시작 (hadoop 사용자로 실행)
echo "[BOOT] Starting DataNode..."
su hadoop -c "JAVA_HOME=$JAVA_HOME $HADOOP_HOME/bin/hdfs --daemon start datanode"

echo "[BOOT] Starting NodeManager..."
su hadoop -c "JAVA_HOME=$JAVA_HOME $HADOOP_HOME/bin/yarn --daemon start nodemanager"

# 종료 방지용 대기
tail -f /dev/null
