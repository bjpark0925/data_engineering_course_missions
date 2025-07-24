# Hadoop Multi-Node Cluster with Docker Compose

## 📌 프로젝트 개요

이 프로젝트는 Apache Hadoop의 다중 노드 클러스터를 Docker Compose를 활용하여 구성한 것입니다. Master 노드와 3개의 Worker 노드로 구성되며, 각 컨테이너는 Hadoop 구성 요소(NameNode, DataNode, ResourceManager, NodeManager)를 실행합니다.

---

## 🗂️ 디렉토리 구조

```
├── docker-compose.yml
├── master/
│   ├── Dockerfile
│   ├── entrypoint.sh
│   ├── core-site.xml
│   ├── hdfs-site.xml
│   ├── mapred-site.xml
│   └── yarn-site.xml
├── worker/
│   ├── Dockerfile
│   └── entrypoint.sh
└── scripts/
    ├── modify_config.py
    ├── verify_config.py
    └── restart_hadoop_services.sh
```

---

## 🛠️ Docker 이미지 빌드 및 컨테이너 실행

```bash
docker-compose up --build -d
```

---

## 🔑 컨테이너 진입

```bash
docker exec -it master /bin/bash
```

---

## 💾 HDFS 기본 사용 예시

```bash
# HDFS 디렉토리 생성
hdfs dfs -mkdir /input

# 테스트 파일 업로드
echo "hello world hadoop hello" > /tmp/hdfs_test_file.txt
hdfs dfs -put /tmp/hdfs_test_file.txt /input

# 결과 확인
hdfs dfs -cat /output/part-r-00000
```

---

## 🧠 MapReduce 워드카운트 실행

```bash
hadoop jar $HADOOP_HOME/share/hadoop/mapreduce/hadoop-mapreduce-examples-*.jar wordcount /input /output
```

### ✅ 출력 예시

```text
hadoop	1
hello	2
world	1
```

---

## 🔄 구성 변경 및 서비스 재시작 스크립트

```bash
# 구성값 수정
python3 /scripts/modify_config.py

# Hadoop 서비스 재시작
bash /scripts/restart_hadoop_services.sh

# 설정 검증
python3 /scripts/verify_config.py
```

### ✅ 실행 예시 출력

#### 🔧 modify\_config.py

```text
Processing directory: /master

✔ Backed up /master/core-site.xml → /master/core-site.xml.bak

→ fs.defaultFS updated: hdfs://master:9000 → hdfs://namenode:9000

→ hadoop.tmp.dir added with value: /hadoop/tmp

→ io.file.buffer.size added with value: 131072

Modified core-site.xml

✔ Backed up /master/hdfs-site.xml → /master/hdfs-site.xml.bak

→ dfs.replication updated: 3 → 2

→ dfs.blocksize added with value: 134217728

→ dfs.namenode.name.dir updated: file:///opt/hadoop_tmp/dfs/name → /hadoop/dfs/name

Modified hdfs-site.xml

✔ Backed up /master/mapred-site.xml → /master/mapred-site.xml.bak

→ mapreduce.jobhistory.address added with value: namenode:10020

→ mapreduce.task.io.sort.mb added with value: 256
```

#### ♻️ restart\_hadoop\_services.sh

```text
[INFO] Stopping HDFS...
[INFO] Stopping YARN...
[INFO] Starting HDFS...
[INFO] Starting YARN...
```

#### 🔍 verify\_config.py

```text
PASS: ['hdfs', 'getconf', '-confKey', 'fs.defaultFS'] -> hdfs://namenode:9000
PASS: ['hdfs', 'getconf', '-confKey', 'hadoop.tmp.dir'] -> /hadoop/tmp
PASS: ['hdfs', 'getconf', '-confKey', 'io.file.buffer.size'] -> 131072
PASS: ['hdfs', 'getconf', '-confKey', 'dfs.replication'] -> 2
PASS: ['hdfs', 'getconf', '-confKey', 'dfs.blocksize'] -> 134217728
PASS: ['hdfs', 'getconf', '-confKey', 'dfs.namenode.name.dir'] -> /hadoop/dfs/name
```

---

## ⚙️ 구현 시 고려한 사항

- Master 컨테이너에서는 hostname을 `namenode`로 설정하여 HDFS URI `hdfs://namenode:9000` 사용
- Worker 컨테이너는 NodeManager 및 DataNode로 구성
- 모든 컨테이너는 `hadoop` 네트워크에서 통신
- `entrypoint.sh`에서 환경변수 설정 및 구성 파일 복사 수행

---

## 📌 주요 서비스 포트

| 서비스             | 포트   | 설명 |
| --------------- | ---- | -- |
| NameNode Web UI | 9870 |    |

| [http://localhost:9870](http://localhost:9870) |      |                                                |
| ---------------------------------------------- | ---- | ---------------------------------------------- |
| ResourceManager UI                             | 8088 | [http://localhost:8088](http://localhost:8088) |

---

## ✅ 마무리

- 다중 노드 클러스터 구성 및 WordCount 잡 실행까지 성공
- 문제 해결 과정 포함: 설정 파일 재반영, 데몬 재시작, 수동 포맷 등
- 과제 요구사항 충족 완료

---

✅ **작성자**: [Your Name or GitHub ID]\
📅 **작성일**: 2025-07-24

