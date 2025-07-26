# W3M5 - Average Rating of Movies using MapReduce

## 🎓 목표

Apache Hadoop 과 MapReduce를 활용해, MovieLens 20M Dataset의 `ratings.csv`를 통해 **각 영화의 평균 평점을 계산**하기

---

## 📁 데이터셋 정보

과제의 목적이 **각 영화의 평균 평점 계산**이므로, 필요한 파일은 `ratings.csv` 하나뿐입니다.

### ✅ ratings.csv 구조
| 컬럼 이름 | 설명               |
|-----------|--------------------|
| userId    | 사용자 ID          |
| movieId   | 영화 ID            |
| rating    | 평점 (0.5 ~ 5.0)   |
| timestamp | Unix 시간 (미사용) |

### ✅ 필요한 컬럼
| 필요 여부 | 컬럼     | 이유                  |
|-----------|----------|-----------------------|
| ❌        | userId   | 사용자 정보는 불필요  |
| ✅        | movieId  | 그룹핑 기준 (Key)     |
| ✅        | rating   | 평균 계산을 위한 값   |
| ❌        | timestamp| 분석 대상 아님        |

### ❌ 사용하지 않는 파일 목록
| 파일명              | 용도                   | 과제 관련성 |
|---------------------|------------------------|--------------|
| genome-scores.csv   | 태그 관련 점수         | ❌           |
| genome-tags.csv     | 태그 이름              | ❌           |
| links.csv           | 영화의 외부 링크       | ❌           |
| movies.csv          | 영화 ID, 제목, 장르    | ❌ (*후처리용 가능) |
| tags.csv            | 유저가 남긴 자유 태그 | ❌           |

✅ 결론: `ratings.csv`만 있으면 W3M5 MapReduce 작업 수행에 충분합니다.

---

## ✅ 폴더 구조

```plaintext
M4/
├── docker-compose.yml
├── master/
│   ├── Dockerfile
│   ├── entrypoint.sh
│   ├── *.xml (설정 파일)
│   ├── mapper.py
│   ├── reducer.py
│   └── ssh/
└── worker/
    ├── Dockerfile
    ├── entrypoint.sh
    └── *.xml (설정 파일)
```


## ♻️ 프로그래밍 컴파일 및 실행 절차

### 0. 데이터셋 다운로드
- url: https://grouplens.org/datasets/movielens/20m/
- ml-20m.zip 다운로드 후 프로젝트 루트(M5 디렉토리)에 압축 해제

### 1. 도커 이미지 빌드 & 컨테이너 실행

```bash
docker-compose build
docker-compose up -d
docker exec -it master /bin/bash
```

### 2. `ratings.csv` 파일 복사 (호스트 → 컨테이너)

```bash
exit  # 컨테이너 내부에서 나와서 실행

docker cp ./ml-20m/ratings.csv master:/root/ratings.csv
```

### 3. HDFS에 데이터 업로드

```bash
docker exec -it master /bin/bash

# HDFS 입력 디렉토리 생성
hdfs dfs -mkdir -p /input-M5

# ratings.csv 업로드
hdfs dfs -put /root/ratings.csv /input-M5/
```

### 4. HDFS 업로드 결과 확인

```bash
head -n 5 /root/ratings.csv
```

결과:

```
userId,movieId,rating,timestamp
1,2,3.5,1112486027
1,29,3.5,1112484676
1,32,3.5,1112484819
1,47,3.5,1112484727
```

```bash
hdfs dfs -ls /input-M5
```

결과:

```
-rw-r--r--   3 root supergroup  533444411 2025-07-26 15:30 /input-M5/ratings.csv
```

```bash
hdfs dfs -cat /input-M5/ratings.csv | head -n 5
```

결과:

```
userId,movieId,rating,timestamp
1,2,3.5,1112486027
1,29,3.5,1112484676
1,32,3.5,1112484819
1,47,3.5,1112484727
```

### 5. `/output-M5` 존재 확인 및 삭제

```bash
hdfs dfs -test -d /output-M5 && echo "✔️ /output-M5 exists" || echo "❌ /output-M5 does not exist"
hdfs dfs -rm -r /output-M5   # (존재 시 삭제)
```

### 6. MapReduce 수행

```bash
hadoop jar $HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-*.jar \
  -input /input-M5/ratings.csv \
  -output /output-M5 \
  -file /opt/hadoop/mapper.py \
  -file /opt/hadoop/reducer.py \
  -mapper mapper.py \
  -reducer reducer.py
```

### 7. 결과 확인

```bash
hdfs dfs -ls /output-M5
```

결과:

```
Found 2 items
-rw-r--r--   3 root supergroup          0 2025-07-26 15:33 /output-M5/_SUCCESS
-rw-r--r--   3 root supergroup     291211 2025-07-26 15:33 /output-M5/part-00000
```

```bash
hdfs dfs -cat /output-M5/part-* | head -n 10
```

결과:

```
1       3.92
10      3.43
100     3.22
1000    3.11
100003  3.67
100006  2.50
100008  3.42
100010  2.80
100013  3.20
100015  2.00
```

### 8. HDFS에서 로컬로 결과 가져오기 (get)

```bash
hdfs dfs -get /output-M5 /root/output-M5-local
ls /root/output-M5-local
cat /root/output-M5-local/part-* | head -n 10
exit
```

### 9. 프로젝트 루트(M5 디렉토리)에 복사

```bash
docker cp master:/root/output-M5-local ./output-M5-local
cat ./output-M5-local/part-* | head -n 10
```

---

## 🔍 출력 결과 해석 및 검증
- `part-00000` 파일은 `movieId\t평균 평점` 형식으로 구성됨
- `\t` (탭 문자)가 구분자이며, 기본적으로 movieId 순으로 정렬됨

예시:
```
1       3.92
1000    3.11
100015  2.00
```

- 추가적으로 `movies.csv`와 Join하면 영화 제목까지 붙여서 분석 가능 (선택 사항)

---

## ✅ 과제 수행 결과 요약
- ✔️ MovieLens 20M Dataset을 활용한 평균 평점 계산 MapReduce 구현
- ✔️ Python 기반 Mapper / Reducer 작성 및 Hadoop Streaming 적용
- ✔️ `/input-M5`, `/output-M5` 경로를 이용한 HDFS 입출력 수행
- ✔️ 출력 결과를 로컬에서 검증 및 저장 완료

