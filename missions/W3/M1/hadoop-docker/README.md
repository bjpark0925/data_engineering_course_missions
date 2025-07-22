
# 🐘 Hadoop Single Node Cluster on Docker

이 프로젝트는 Docker를 사용하여 Apache Hadoop 단일 노드 클러스터를 구성하는 방법을 설명합니다. 이 환경은 HDFS 기본 작업, 데이터 영속성, 클러스터 구성에 대한 학습과 실습을 목적으로 합니다.

---

## 📦 1. Docker 이미지 빌드

### 🔧 사전 조건
- OS: Windows + WSL(Ubuntu 20.04)
- Docker 설치 완료
- Hadoop 버전: 3.3.6

### 📁 디렉토리 구성
```
hadoop-docker/
│
├── Dockerfile
├── entrypoint.sh
├── core-site.xml
├── hdfs-site.xml
├── mapred-site.xml
└── yarn-site.xml
```

### 🛠️ 이미지 빌드 명령어
```bash
docker build -t hadoop-single-node .
```

---

## 🚀 2. 컨테이너 실행

### 🔐 데이터 영속성 볼륨 설정
컨테이너가 재시작되더라도 데이터 유지되도록 호스트 디렉토리 마운트:

```bash
docker run -it   --privileged   -p 9870:9870   -p 9864:9864   --name hadoop-single-node-container   -v ~/hadoop-data/dfs/name:/opt/hadoop_tmp/dfs/name   -v ~/hadoop-data/dfs/data:/opt/hadoop_tmp/dfs/data   hadoop-single-node
```

- `9870`: HDFS NameNode 웹 UI
- `9864`: DataNode 웹 포트
- `--privileged`: sshd 실행을 위한 권한 설정

---

## ⚙️ 3. Hadoop 구성 요약

### 환경 변수
```bash
JAVA_HOME=/usr/lib/jvm/java-11-openjdk-amd64
HADOOP_HOME=/opt/hadoop
PATH=$PATH:$HADOOP_HOME/bin:$HADOOP_HOME/sbin
```

### core-site.xml
```xml
<property>
  <name>fs.defaultFS</name>
  <value>hdfs://localhost:9000</value>
</property>
```

### hdfs-site.xml
```xml
<property>
  <name>dfs.replication</name>
  <value>1</value>
</property>
<property>
  <name>dfs.namenode.name.dir</name>
  <value>file:///opt/hadoop_tmp/dfs/name</value>
</property>
<property>
  <name>dfs.datanode.data.dir</name>
  <value>file:///opt/hadoop_tmp/dfs/data</value>
</property>
<property>
  <name>dfs.webhdfs.enabled</name>
  <value>true</value>
</property>
<property>
  <name>dfs.namenode.http-address</name>
  <value>0.0.0.0:9870</value>
</property>
```

---

## 🧪 4. HDFS 기본 작업

### 컨테이너 접속
```bash
docker exec -it hadoop-single-node-container /bin/bash
```

### 파일 업로드
```bash
# 로컬 → 컨테이너 복사
docker cp ./data.txt hadoop-single-node-container:/root/data.txt

# HDFS 디렉토리 생성 및 업로드
hdfs dfs -mkdir -p /data
hdfs dfs -put /root/data.txt /data/
```

### 파일 확인
```bash
hdfs dfs -ls /data
hdfs dfs -cat /data/data.txt
```

---

## 🌐 5. 웹 UI 접속

브라우저에서 접속:
```
http://localhost:9870
```

- 파일 시스템 구조 확인 가능
- 파일 업로드 기능은 제공되지 않음 (CLI 사용)

---

## 📄 6. 참고 사항

- 모든 Hadoop 데몬은 `start-dfs.sh`를 통해 시작됩니다.
- `entrypoint.sh`는 sshd 및 Hadoop 포맷 → 데몬 시작 → bash 진입 흐름을 포함합니다.
- Web UI 업로드를 원할 경우 Hue 등의 별도 도구 사용 필요

---

## ✅ 완료 체크리스트

- [x] Docker 기반 Hadoop 클러스터 빌드
- [x] 자동 서비스 실행
- [x] 호스트 ↔ HDFS 데이터 접근
- [x] 영속성 설정
- [x] 파일 업로드 및 조회 테스트 완료
