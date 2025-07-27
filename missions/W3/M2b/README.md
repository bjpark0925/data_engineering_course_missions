# W3M2b - Hadoop 설정 파일 이해

## 🎯 과제 개요

Apache Hadoop 다중 노드 클러스터를 Docker 기반으로 구성하고, 다음 설정 파일들을 주어진 값으로 변경 및 검증합니다:

- `core-site.xml`, `hdfs-site.xml`, `mapred-site.xml`, `yarn-site.xml`

---

## 🗂️ 프로젝트 구성

```
.
├── docker-compose.yml
├── config/                       # Hadoop 설정 파일 및 workers 목록
│   ├── core-site.xml
│   ├── hdfs-site.xml
│   ├── mapred-site.xml
│   ├── yarn-site.xml
│   └── workers
├── master/
│   ├── Dockerfile
│   ├── entrypoint.sh
│   └── ssh/
├── worker/
│   ├── Dockerfile
│   └── entrypoint.sh
├── scripts/
│   ├── modify_config.py          # 설정 변경
│   ├── verify_config.py          # 설정 검증
│   └── restart_hadoop_services.sh
└── hadoop-data/                  # 각 노드별 HDFS 데이터 경로 (볼륨)
```

---

## ⚙️ 실행 절차 요약

### ✅ 1. 도커 이미지 빌드

```bash
docker-compose build
```

### ✅ 2. 컨테이너 실행

```bash
docker-compose up -d
```

### ✅ 3. 마스터 컨테이너 진입

```bash
docker exec -it master /bin/bash
```

---

## 🛠️ 설정 변경 및 재시작

### ✅ 4. 설정 변경 전 검증

```bash
python3 /scripts/verify_config.py
```

### ✅ 5. 설정 변경 수행

```bash
python3 /scripts/modify_config.py /opt/hadoop/etc/hadoop
```

- 기존 XML 파일은 `.bak` 확장자로 자동 백업됨

### ✅ 6. Hadoop 서비스 재시작

```bash
chmod +x /scripts/restart_hadoop_services.sh
/scripts/restart_hadoop_services.sh
```

---

## 🔎 설정 변경 후 검증

```bash
python3 /scripts/verify_config.py
```

---

## 📂 HDFS 테스트

```bash
echo "test hadoop with mapreduce and yarn" > test.txt
hdfs dfs -mkdir -p /test
hdfs dfs -put test.txt /test/
hdfs fsck /test/test.txt -files -blocks -locations
```

---

## 🧪 MapReduce 워드카운트 테스트

```bash
hdfs dfs -mkdir -p /input
hdfs dfs -put test.txt /input/
hadoop jar $HADOOP_HOME/share/hadoop/mapreduce/hadoop-mapreduce-examples-*.jar wordcount /input /output
hdfs dfs -cat /output/part-r-00000
```

### 🌐 웹 UI 확인

| UI 종류                  | 주소                          |
|--------------------------|-------------------------------|
| HDFS NameNode UI         | http://localhost:9870         |
| YARN ResourceManager UI  | http://localhost:8088         |
| JobHistory Server UI     | http://localhost:19888        |


---

## ✅ scripts 내용

- `modify_config.py`: 설정 파일을 지정된 값으로 수정하며 `.bak` 백업 자동 생성
- `verify_config.py`: XML 파일 직접 파싱하여 설정값 검증
- `restart_hadoop_services.sh`: 모든 데몬 재시작 + `jps` 출력 확인 포함

---

## 📦 기존과 차별화된 점

- xml 파일들을 config 폴더 내에 두어, master와 worker에서 중복되는 내용을 줄임
- root 권한으로만 hadoop을 실행하지 않고, hadoop 사용자를 생성해 실행함
