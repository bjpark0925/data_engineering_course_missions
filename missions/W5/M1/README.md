# 🗽 NYC Yellow Taxi RDD 분석 - Spark 프로젝트

본 프로젝트는 NYC 옐로우 택시의 2025년 6월 데이터를 기반으로, Apache Spark RDD API를 활용하여 수익 및 운행 거리 통계를 분석하는 분산 데이터 처리 시스템입니다.

---

## 📁 디렉토리 구조

```
M1/
├── app/
│   ├── preprocess.py              # 전처리 스크립트 (Pandas 기반)
│   └── rdd_analysis.py            # RDD 분석 스크립트 (Spark 기반)
├── data/
│   └── input/
│       └── yellow_tripdata_2025-06.parquet
├── output/
│   ├── overall_metrics.txt        # 전체 지표 요약
│   ├── daily_summary_2025-06.csv  # 날짜별 통계
│   └── debug_rdd_output/          # RDD DAG 유도용 saveAsTextFile 결과
├── scripts/
│   ├── submit-preprocess.sh       # 전처리 제출 스크립트
│   └── submit-rdd.sh              # RDD 분석 제출 스크립트
├── docker-compose.yml             # Spark 클러스터 환경 설정
└── README.md
```

---

## ⚙️ 실행 명령어

### 1. Spark 클러스터 실행
```bash
docker-compose up -d --build
```

### 2. 전처리 작업 실행 (Pandas)
```bash
bash scripts/submit-preprocess.sh
```

### 3. RDD 분석 실행 (Spark)
```bash
bash scripts/submit-rdd.sh
```

---

## 📊 분석 지표

- 총 운행 건수
- 총 수익
- 평균 운행 거리
- 날짜별 운행 요약

분석 결과는 `output/overall_metrics.txt`, `output/daily_summary_2025-06.csv`에 저장됩니다.

---

## 🧠 Spark Web UI (DAG 시각화)

Spark DAG 시각화를 위해 `.saveAsTextFile()` 메서드를 통해 다음 경로로 출력을 저장합니다.

```
/opt/spark-data/output/debug_rdd_output/
```

Spark UI에서 실행된 애플리케이션 클릭 → **"Jobs"** → **"DAG Visualization"** 클릭 시 DAG 그래프를 확인할 수 있습니다.

📸 DAG 시각화 예시:

![DAG Screenshot](dag_screenshot.png)

---

## ✅ 완료 메시지 예시

```bash
📊 전체 지표
🚕 총 운행 건수: 2,910,978건
💰 총 수익: $58,793,520.98
📏 평균 운행 거리: 3.53 miles

📁 날짜별 요약 저장 완료: /opt/spark-data/output/daily_summary_2025-06.csv
✅ RDD 분석 완료
```
