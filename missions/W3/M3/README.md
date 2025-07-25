# W3M3 - Word Count using MapReduce

## 📚 과제 개요

목표: Apache Hadoop의 MapReduce 프레임워크를 활용해 영어 e-book 텍스트 파일의 단어 출현 빈도 계산하는 프로그램 작성 및 실행

---

## ✅ 기능 요약

- Python으로 작성된 Mapper와 Reducer 스크립트를 Hadoop Streaming으로 실행
- 입력 파일은 Project Gutenberg에서 제공하는 **영문 e-book (Romeo and Juliet)** 사용
- 결과는 단어별 출현 빈도를 내림차순으로 정렬하여 HDFS에 저장

---

## 🔄 M2a 대비 변경점

- `master` 폴더에 MapReduce 스크립트 추가:
  - `mapper.py`: 입력 텍스트에서 단어 추출 및 (word, 1) 출력
  - `reducer.py`: 단어별 총합 계산 후 빈도 기준 내림차순 정렬 출력
- `master/Dockerfile`에 아래 라인 추가:
  ```dockerfile
  COPY mapper.py /opt/hadoop/mapper.py
  COPY reducer.py /opt/hadoop/reducer.py
  RUN chmod +x /opt/hadoop/mapper.py /opt/hadoop/reducer.py
  ```

---

## 🐳 Docker 환경 설정 및 실행

### 1. Docker 이미지 빌드

```bash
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

## 📁 입력 파일 준비 및 업로드

### 1. Romeo and Juliet 다운로드 (로컬)

```bash
wget https://www.gutenberg.org/cache/epub/1513/pg1513.txt -O Romeo_and_Juliet.txt
```

### 2. master 컨테이너로 복사

```bash
docker cp Romeo_and_Juliet.txt master:/root/romeo.txt
```

### 3. HDFS에 업로드

```bash
docker exec -it master /bin/bash
hdfs dfs -mkdir -p /input
hdfs dfs -put /root/romeo.txt /input/
```

### 4. 업로드 확인

```bash
hdfs dfs -ls /input
hdfs dfs -cat /input/romeo.txt | head -n 20
```

#### 예시 출력
```
-rw-r--r--   3 root supergroup     169541 2025-07-25 14:47 /input/romeo.txt
The Project Gutenberg eBook of Romeo and Juliet

This ebook is for the use of anyone anywhere in the United States and
most other parts of the world at no cost and with almost no restrictions
whatsoever. You may copy it, give it away or re-use it under the terms
of the Project Gutenberg License included with this ebook or online
...
```

---

## 🧠 MapReduce 작업 실행

### 1. 작업 실행 명령

```bash
hadoop jar $HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-*.jar \
  -input /input/romeo.txt \
  -output /output/romeo_wordcount \
  -mapper /opt/hadoop/mapper.py \
  -reducer /opt/hadoop/reducer.py \
  -file /opt/hadoop/mapper.py \
  -file /opt/hadoop/reducer.py
```

### 2. 결과 확인

```bash
hdfs dfs -cat /output/romeo_wordcount/part-00000 | head -n 20
```

또는 결과를 로컬로 복사 후 확인:

```bash
hdfs dfs -get /output/romeo_wordcount ./wordcount_result
cat wordcount_result/part-00000
```

#### 예시 출력
```
the     877
and     806
i       659
to      626
a       547
of      518
in      394
is      372
that    369
you     368
my      356
s       324
romeo   320
with    300
not     287
thou    278
me      266
this    266
for     251
it      244
...
wrenching       1
wretchedness    1
wring           1
writes          1
wronged         1
yard            1
yellow          1
yesternight     1
yielding        1
yoke            1
yon             1
youngest        1
```

---

## 📌 과제 완료 체크리스트

- [x] Hadoop 클러스터 정상 기동 (master + 3 workers)
- [x] Romeo and Juliet 텍스트 업로드 완료
- [x] MapReduce 스크립트 작성 및 실행
- [x] 단어 빈도 결과 확인
- [x] README 문서화

---

## 📚 참고

- eBook 출처: [Project Gutenberg - Romeo and Juliet](https://www.gutenberg.org/ebooks/1513)
- Hadoop Streaming Documentation: https://hadoop.apache.org/docs/current/hadoop-streaming/HadoopStreaming.html
