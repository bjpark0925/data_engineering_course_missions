#!/bin/bash

#!/bin/bash

echo "[BOOT] Starting ssh..."
service ssh start

# SSH 키 권한 설정 (안 하면 SSH 접속 거부됨)
chmod 600 /root/.ssh/id_rsa
chmod 600 /root/.ssh/id_rsa.pub
chmod 600 /root/.ssh/authorized_keys

echo "[BOOT] Starting DataNode..."
hdfs --daemon start datanode

echo "[BOOT] Starting NodeManager..."
yarn --daemon start nodemanager

# 종료 방지용 대기
tail -f /dev/null
