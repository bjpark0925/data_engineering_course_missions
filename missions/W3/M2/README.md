# W3M2a - Docker 기반 Hadoop 다중 노드 클러스터

본 프로젝트는 Docker와 Docker Compose를 이용해 **Apache Hadoop 다중 노드 클러스터(Master + 3 Worker)**를 구축하고, **HDFS 및 MapReduce 작업을 수행**하는 실습입니다.

---

## 📁 프로젝트 구조

```
M2/
├── docker-compose.yml
├── master/
│   ├── Dockerfile
│   ├── entrypoint.sh
│   ├── core-site.xml
│   ├── hdfs-site.xml
│   ├── mapred-site.xml
│   ├── yarn-site.xml
│   ├── workers
│   └── ssh/
│       ├── id_rsa
│       ├── id_rsa.pub
│       └── authorized_keys
└── worker/
    ├── Dockerfile
    ├── entrypoint.sh
    ├── core-site.xml
    ├── hdfs-site.xml
    ├── mapred-site.xml
    └── yarn-site.xml
```

---

## ⚙️ 사전 요구사항

- Docker
- Docker Compose

---

## 🚀 클러스터 실행 절차

### 1. Docker 이미지 빌드

```bash
# 루트 디렉토리(M2)에서 실행
docker-compose build
```

### 2. 컨테이너 실행

```bash
docker-compose up -d
```

### 3. 마스터 컨테이너 진입

```bash
docker exec -it master /bin/bash
```

---

## 🔧 Hadoop 서비스 기동(마스터 컨테이너 내부에서 진행)

### 1. HDFS 및 YARN 데몬 자동 실행

- 마스터: `start-dfs.sh`, `start-yarn.sh`가 `entrypoint.sh`에서 자동 실행됨
- 워커: `hdfs --daemon start datanode`, `yarn --daemon start nodemanager` 자동 실행됨

### 2. HDFS 상태 확인

```bash
hdfs dfsadmin -report
```

→ `Live datanodes: 3` 출력 확인

```bash
jps
```

→ `NameNode, SecondaryNameNode, ResourceManager, Jps` 출력 확인

```bash
ssh worker1 jps
ssh worker2 jps
ssh worker3 jps
```

→ `DataNode, NodeManager, Jps` 출력 확인

- jps란?
    Java Virtual Machine Process Status Tool의 약자
    하둡은 야후의 Nutch 프로젝트에서 파생되어, Java로 작성된 프레임워크이다.
    기본적으로 Java로 동작하지만
    Streaming API를 통해 Python으로 MapReduce를 작성해도 Hadoop 환경에서 실행할 수 있음

---

## 📂 HDFS 기본 작업(마스터 컨테이너 내부에서 진행)

### 1. HDFS 디렉토리 생성

```bash
hdfs dfs -mkdir -p /user/root/test
```

### 2. 로컬 파일 업로드

```bash
echo "Hello Hadoop Cluster!" > sample.txt
hdfs dfs -put sample.txt /user/root/test/
```

### 3. 다운로드 및 내용 확인

```bash
hdfs dfs -get /user/root/test/sample.txt downloaded.txt
cat downloaded.txt
```

---

## 🧠 MapReduce 샘플 작업(마스터 컨테이너 내부에서 진행)

### 1. 입력 파일 준비 및 업로드

```bash
mkdir input_dir
echo "foo bar foo hadoop foo bar" > input_dir/file01.txt
echo "hadoop map reduce example map map foo" > input_dir/file02.txt

hdfs dfs -mkdir /input
hdfs dfs -put input_dir/* /input/
```

### 2. WordCount 실행

```bash
yarn jar $HADOOP_HOME/share/hadoop/mapreduce/hadoop-mapreduce-examples-*.jar wordcount /input /output
```

### 3. 결과 확인

```bash
hdfs dfs -cat /output/part-r-00000
```

예시 출력:
```
bar     2
example 1
foo     4
hadoop  2
map     3
reduce  1
```

---

## 🌐 웹 UI 정보

- **HDFS Web UI**: [http://localhost:9870](http://localhost:9870)
- **YARN ResourceManager UI**: [http://localhost:8088](http://localhost:8088)

---

## 💾 데이터 영속성

다음 경로들은 로컬 디렉토리와 볼륨 마운트되어 있어 컨테이너 재시작 시에도 데이터가 유지됩니다.

- `/opt/hadoop_tmp/dfs/name` → `./hadoop-data/name`
- `/opt/hadoop_tmp/dfs/data` → `./hadoop-data/data`

### 테스트 방법

```bash
# 컨테이너 중지
docker-compose down

# 컨테이너 재시작
docker-compose up -d

# 마스터 컨테이너 재접속 후 파일 확인
docker exec -it master /bin/bash
hdfs dfs -ls -R /
```

---

## 📝 참고 사항

- `WARN util.NativeCodeLoader: Unable to load native-hadoop library...` 메시지는 무시해도 무방합니다.
- MapReduce 실행 실패 시, `mapred-site.xml`에 `HADOOP_MAPRED_HOME` 관련 설정을 추가해야 합니다.

---

## ✅ 미션 완료 체크리스트

- [x] Hadoop 다중 노드 클러스터 Docker 기반 구축
- [x] SSH 통신 및 데몬 자동 실행
- [x] HDFS 기본 작업 수행
- [x] MapReduce 잡 실행 성공
- [x] 데이터 영속성 검증 완료
- [x] 웹 UI 접근 가능

---

미션을 통해 Hadoop 클러스터의 구조와 작동 원리를 이해하고, Docker 기반 클러스터 환경을 구성할 수 있었습니다.
