# 📦 Hadoop Single-Node Cluster on Docker

이 문서는 Apache Hadoop 단일 노드 클러스터를 Docker 환경에서 구축하고 실행하기 위한 안내서입니다. Dockerfile, 설정 파일 및 entrypoint 스크립트를 활용하여 HDFS 설정, 데몬 실행, 파일 업로드 등을 자동화합니다.

---

## 📌 프로젝트 개요

- **목표**: Docker 기반으로 단일 노드 Hadoop 클러스터를 구성하고, HDFS를 실습합니다.
- **구성 요소**:
  - Ubuntu 20.04
  - Hadoop 3.3.6
  - OpenJDK 11
  - HDFS 설정파일 (4종)
  - entrypoint.sh 자동 실행 스크립트

---

## 🏗️ 사전 준비사항

- Docker 설치 완료 ([https://docs.docker.com/get-docker](https://docs.docker.com/get-docker))
- 작업 디렉토리 구조 예:

```bash
/your/project/path/hadoop-docker/
├── Dockerfile
├── entrypoint.sh
├── core-site.xml
├── hdfs-site.xml
├── mapred-site.xml
└── yarn-site.xml
```

---

## 🧱 Docker 이미지 빌드

```bash
docker build -t hadoop-single-node .
```

---

## 🚀 컨테이너 실행

```bash
docker run -it -p 9870:9870 --name hadoop-single-node-container hadoop-single-node
```

- 포트 `9870`은 HDFS 웹 UI 접속을 위해 외부에 노출합니다.

---

## 📂 HDFS 작업 예시 (컨테이너 내부에서 수행)

```bash
# 데몬 확인
jps
# 예: NameNode, DataNode 프로세스 출력

# HDFS 디렉토리 생성
hdfs dfs -mkdir -p /user/root

# 로컬 파일 생성 및 업로드
echo "Hello Hadoop" > test.txt
hdfs dfs -put test.txt /user/root/

# 업로드 확인
hdfs dfs -ls /user/root/

# 파일 내용 조회
hdfs dfs -cat /user/root/test.txt
```

---

## 🌐 웹 UI 접속

- 브라우저에서 다음 주소로 접속:

```
http://localhost:9870
```

- 클러스터 상태, 파일 시스템 구조 등을 확인할 수 있습니다.

---

## 💾 데이터 영속성

- Hadoop 데이터는 `/opt/hadoop_tmp/dfs` 하위에 저장됩니다.
- 해당 디렉토리는 컨테이너 내부에서 생성되며, 재시작 시에도 유지됩니다.
- 필요 시 `VOLUME` 또는 `-v` 옵션으로 호스트 디렉토리와 연결 가능

---

## 📄 제출 파일

- `Dockerfile`
- `entrypoint.sh`
- Hadoop 설정파일 4종:
  - `core-site.xml`
  - `hdfs-site.xml`
  - `mapred-site.xml`
  - `yarn-site.xml`

---

## ✅ 예상 결과

- 컨테이너 실행 시 자동으로 namenode, datanode 실행
- HDFS에 디렉토리 생성 및 파일 업로드 가능
- 웹 UI 접근 가능 (`localhost:9870`)
- 컨테이너 재시작 시 데이터 유지

---

## 📬 문의

실행 중 문제가 발생하면 다음을 확인하세요:

- `entrypoint.sh`에 `JAVA_HOME`이 정확히 설정되었는지
- XML 설정파일에 문법 오류가 없는지
- `namenode`가 포맷되었는지 (`/opt/hadoop_tmp/dfs/name/current` 존재 여부)

---

이를 통해 Hadoop 클러스터 구성 및 Docker 활용 능력을 향상시킬 수 있습니다.

