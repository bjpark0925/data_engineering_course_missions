# W3M6 - Amazon Product Review Analysis with Hadoop MapReduce

## 📌 미션 개요
Apache Hadoop의 MapReduce 프레임워크를 사용하여 **Amazon Appliances 리뷰 데이터셋**에서 각 상품(ASIN)의 **리뷰 개수**와 **평균 평점**을 계산합니다. 
분산 환경에서 대용량 리뷰 데이터를 처리하는 MapReduce 작업을 실습합니다.

---

## 📂 사용한 데이터셋
- **다운로드 URL**: https://mcauleylab.ucsd.edu/public_datasets/data/amazon_2023/raw/review_categories/Appliances.jsonl.gz
- **카테고리**: Appliances
- **형식**: JSON Lines (.jsonl)
- **사이즈**: 2023 버전 기준 약 **930MB**
- **출처 URL**: [Amazon Reviews 2023 (McAuley Lab)](https://amazon-reviews-2023.github.io/)

### ▪ 데이터 필드 구성
| **Field** | **Type** | **Explanation** |
|----------|----------|------------------|
| `rating` | float | Rating of the product (1.0 ~ 5.0) |
| `title` | str | Title of the user review |
| `text` | str | Text body of the user review |
| `images` | list | User-uploaded images (small/medium/large URLs) |
| `asin` | str | Product ID (used in this task) |
| `parent_asin` | str | Parent product ID (for meta reference) |
| `user_id` | str | Reviewer ID |
| `timestamp` | int | Unix timestamp |
| `verified_purchase` | bool | Whether purchase is verified |
| `helpful_vote` | int | Helpful votes for the review |

---

## 🗂 디렉토리 구조 예시

```
M6/
├── docker-compose.yml
├── Appliances.jsonl
├── master/
│   ├── Dockerfile
│   ├── entrypoint.sh
│   ├── core-site.xml
│   ├── hdfs-site.xml
│   ├── mapred-site.xml
│   ├── yarn-site.xml
│   ├── workers
│   ├── mapper.py
│   ├── reducer.py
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

## 💡 프로그램 구성

- `mapper.py`: JSONL 데이터에서 `asin`, `rating`을 추출하여 `asin \t rating` 형식으로 출력
- `reducer.py`: 상품 ID별 리뷰 개수, 평균 평점 계산 및 출력 (평균 평점 기준 내림차순 정렬 포함)

---

## 🛠️ 컴파일 및 실행 방법

### 1. Docker 이미지 빌드 & 실행
```bash
docker-compose build
docker-compose up -d
```

### 2. 마스터 컨테이너 진입
```bash
docker exec -it master /bin/bash
```

---

## 📤 입력 데이터 준비 및 업로드

### 3. 데이터셋 업로드
```bash
# 루트 디렉토리(M6)에 Appliances.jsonl 파일이 다운로드 되어 있어야 함
exit                      # 컨테이너 종료
ls -lh /Appliances.jsonl  # 업로드 전 확인

docker cp ./Appliances.jsonl master:/Appliances.jsonl
docker exec -it master /bin/bash
```

### 4. HDFS 환경 확인
```bash
hdfs dfsadmin -report
```

### 5. HDFS 입력 디렉토리 생성 및 업로드
```bash
hdfs dfs -mkdir -p /input-M6
hdfs dfs -put /Appliances.jsonl /input-M6/
hdfs dfs -ls /input-M6
```

#### 예시 결과
```
-rw-r--r--   3 root supergroup  929451412 2025-07-26 17:30 /input-M6/Appliances.jsonl
```

---

## ⚙️ MapReduce 작업 실행

### 6. 기존 `/output-M6` 디렉토리 존재 여부 확인 및 삭제
```bash
hdfs dfs -test -d /output-M6 && echo "✅ 존재함" || echo "⭕ 없음"
hdfs dfs -rm -r /output-M6 # 존재 시 삭제 필수
```

### 7. MapReduce 실행
```bash
hadoop jar $HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-*.jar \
  -input /input-M6/Appliances.jsonl \
  -output /output-M6 \
  -file /opt/hadoop/mapper.py \
  -file /opt/hadoop/reducer.py \
  -mapper mapper.py \
  -reducer reducer.py
```

> 🔍 **작업 진행 상황은 웹 인터페이스에서도 모니터링 가능합니다:**
> - NameNode UI (HDFS): [http://localhost:9870](http://localhost:9870)
> - YARN ResourceManager UI: [http://localhost:8088](http://localhost:8088)

---

## 📈 출력 결과 확인 및 저장

### 8. 결과 일부 확인 (상위 10줄)
```bash
hdfs dfs -cat /output-M6/part-* | head -n 10
```

#### 예시 출력
```
1938887891	1	5.00
7301113188	1	5.00
B00004SQHF	1	5.00
B00004YWK1	1	5.00
...
```

### 9. HDFS 결과를 로컬로 복사
```bash
hdfs dfs -get /output-M6 /root/output-M6-local
exit

docker cp master:/root/output-M6-local ./output-M6-local
```

### 10. 로컬에서 결과 확인
```bash
cat ./output-M6-local/part-00000 | head -n 10
```

---

## 🔎 출력 해석 방법

| 컬럼 | 설명 |
|------|------|
| `asin` | 상품 ID |
| `count` | 리뷰 개수 |
| `average` | 평균 평점 (소수점 둘째 자리) |

- 평균 평점 기준 내림차순 정렬됨

---

## 🧑‍💻 추가 개선 사항 제안
- 리뷰 수가 적은 항목은 신뢰도가 낮을 수 있으므로, 리뷰 수를 기준으로 필터링하는 코드를 추가해볼 수 있음
