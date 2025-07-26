# W3M4 - 트위터 감성 분석 (Sentiment Analysis with Hadoop MapReduce)

[Sentiment140 데이터셋](https://www.kaggle.com/datasets/kazanova/sentiment140)을 활용해 트윗의 감성을 **긍정(positive), 중립(neutral), 부정(negative)**으로 분류하는 Hadoop MapReduce 프로그램을 구성 및 실행하기

---

## ✅ 프로젝트 구조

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

---

## ⚙️ 1. 프로그램 빌드 및 초기화

빌드 전 초기화 명령을 수행합니다:

```bash
sudo rm -rf ./hadoop-data
rm -rf ./master/ssh/known_hosts
```

이후 빌드를 수행합니다:

```bash
# 프로젝트 루트(M4 디렉토리)에서 실행
docker-compose build
docker-compose up -d
docker exec -it master /bin/bash
```

---

## 📦 2. HDFS에 입력 데이터 업로드 방법

1. Kaggle에서 `training.1600000.processed.noemoticon.csv` 다운로드, M4 폴더에 두기
2. 마스터 컨테이너로 복사:

```bash
exit
# 마스터 컨테이너 외부에서 실행
docker cp training.1600000.processed.noemoticon.csv master:/root/
```

3. 마스터 컨테이너 내부에서 확인:
```bash
docker exec -it master /bin/bash
head -n 5 /root/training.1600000.processed.noemoticon.csv
```

📌 결과 예시:

CSV 샘플 (앞 5줄):

```
"0","1467810369","Mon Apr 06 22:19:45 PDT 2009","NO_QUERY","_TheSpecialOne_","@switchfoot http://twitpic.com/2y1zl - Awww, that's a bummer..."
"0","1467810672","Mon Apr 06 22:19:49 PDT 2009","NO_QUERY","scotthamilton","is upset that he can't update his Facebook..."
"0","1467810917","Mon Apr 06 22:19:53 PDT 2009","NO_QUERY","mattycus","@Kenichan I dived many times for the ball..."
"0","1467811184","Mon Apr 06 22:19:57 PDT 2009","NO_QUERY","ElleCTF","my whole body feels itchy and like its on fire "
"0","1467811193","Mon Apr 06 22:19:57 PDT 2009","NO_QUERY","Karoli","@nationwideclass no, it's not behaving at all..."
```


4. 마스터 내부에서 업로드:

```bash
hdfs dfs -mkdir -p /input-M4
hdfs dfs -put /root/training.1600000.processed.noemoticon.csv /input-M4
hdfs dfs -ls /input-M4
```

📌 결과 예시:

```
Found 1 items
-rw-r--r--   3 root supergroup  238803811 2025-07-26 13:18 /input-M4/training.1600000.processed.noemoticon.csv
```



---

## 🧠 3. MapReduce 잡 실행 방법

```bash
hadoop jar $HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-*.jar \
  -files /opt/hadoop/mapper.py,/opt/hadoop/reducer.py \
  -mapper ./mapper.py \
  -reducer ./reducer.py \
  -input /input-M4/training.1600000.processed.noemoticon.csv \
  -output /output-M4
```

> `/output-M4`가 이미 존재하면 삭제 필요:

```bash
hdfs dfs -rm -r /output-M4
```

---

## 📤 4. 결과 출력 확인 및 해석

출력 파일 확인:

```bash
hdfs dfs -ls /output-M4
hdfs dfs -cat /output-M4/part-00000
```

📌 출력 예시:

```
Found 2 items
-rw-r--r--   3 root supergroup          0 2025-07-26 13:29 /output-M4/_SUCCESS
-rw-r--r--   3 root supergroup         32 2025-07-26 13:29 /output-M4/part-00000
```

```
negative    800000
positive    800000
```

### 🎯 해석:
- 감성별 트윗 개수를 의미하며, `mapper.py`에서 `target`값(0/2/4)을 기준으로 분류했습니다.
- 중립(2)는 데이터셋에 포함되지 않아 출력되지 않았습니다 (현재 데이터 기준).

---

## ✅ 결과 수집 (선택 사항)

```bash
hdfs dfs -get /output-M4 /root/output_sentiment_M4
exit
docker cp master:/root/output_sentiment_M4 ./output_sentiment_M4
```

---

## 📚 학습 포인트

- Hadoop Streaming을 통한 Python 기반 MapReduce 실행
- 다중 노드 기반 분산 처리 실습
- 대용량 텍스트 데이터 전처리 및 감성 분류

---