#!/bin/bash

# SSH 데몬 시작
echo "[BOOT] Starting ssh..."
service ssh start

# entrypoint.sh에도 명시적으로 JAVA_HOME 지정해 오류 해결
# 환경 변수 명시
export JAVA_HOME=/usr/lib/jvm/java-11-openjdk-arm64
export HADOOP_HOME=/opt/hadoop
export HADOOP_CONF_DIR=$HADOOP_HOME/etc/hadoop
export PATH=$PATH:$HADOOP_HOME/bin:$HADOOP_HOME/sbin

# 디렉토리 생성
mkdir -p $HADOOP_HOME/logs /opt/hadoop_tmp/dfs/name /opt/hadoop_tmp/dfs/data /hadoop/tmp

# HDFS 포맷 (최초 실행 시)
# /opt/hadoop_tmp/dfs/name: NameNode의 메타데이터 저장소
if [ ! -d "/opt/hadoop_tmp/dfs/name/current" ]; then
  echo "[BOOT] Formatting HDFS namenode..."
  $HADOOP_HOME/bin/hdfs namenode -format -force -nonInteractive
fi

# 데몬 직접 실행 (root로)
echo "[BOOT] Starting HDFS..."
$HADOOP_HOME/bin/hdfs --daemon start namenode

echo "[BOOT] Starting YARN..."
$HADOOP_HOME/bin/yarn --daemon start resourcemanager
$HADOOP_HOME/bin/yarn --daemon start nodemanager

echo "[BOOT] Starting JobHistory Server..."
$HADOOP_HOME/bin/mapred --daemon start historyserver

# 컨테이너 종료 방지용 대기
tail -f /dev/null
