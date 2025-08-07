# NYC Yellow Taxi Analysis - June 2025

🚕 맨해튼 지역의 2025년 6월 옐로우 택시 데이터를 Apache Spark 기반으로 분석한 프로젝트입니다.  
택시 운행 패턴, 날씨 요인(강수량, 기온)과의 상관관계를 탐색하고, 요일/시간대별 수요 패턴을 시각화합니다.

---

## 📁 디렉터리 구조

```
W5M2/
├── app/
│   └── analysis_dataframe.py              # Spark DataFrame 분석 로직
├── data/
│   ├── input/
│   │   ├── yellow_tripdata_2025-06.parquet    # NYC TLC 원본 데이터
│   │   ├── manhattan_weather_2025-06.csv      # 맨해튼 날씨 데이터
│   │   └── taxi_zone_lookup.csv               # 지역 코드 정보
│   ├── processed/
│   │   └── yellow_tripdata_2025-06.cleaned.csv/   # 전처리 후 CSV (part-*.csv)
│   └── output/
│       └── analysis_results_2025-06/              # 분석 결과 저장 위치
├── scripts/
│   └── submit-analysis.sh              # analysis_dataframe.py 실행 스크립트
├── Dockerfile                          # Spark 실행 환경 이미지 정의
├── entrypoint.sh                       # 컨테이너 실행 시 스크립트
├── docker-compose.yml                  # Spark 컨테이너 구성 파일
├── visualize_results.ipynb                 # 분석 결과 시각화 노트북
├── screenshots/dag_screenshot*.png                # Spark UI DAG 시각화 이미지
└── README.md
```

---

## ✅ 프로젝트 실행 방법

### 1. Spark 컨테이너 빌드 및 실행
```bash
docker-compose up -d --build
```

### 2. 마스터 컨테이너 진입
```bash
docker exec -it spark-master bash
```

### 3. 분석 스크립트 실행
```bash
spark-submit app/analysis_dataframe.py
```

### 4. 분석 결과 시각화
```bash
jupyter notebook visualize_results.ipynb
```

---

## 📊 분석 내용 및 DAG 설명

### 🧱 Spark Transformations & Actions

| 유형           | 사용 예시                                                       |
|----------------|------------------------------------------------------------------|
| Transformation | `.filter()`, `.withColumn()`, `.join()`, `.groupBy()` 등         |
| Action         | `.collect()`, `.count()`, `.toPandas()`, `.write.csv()` 등       |

- **Lazy Evaluation**: 모든 변환은 실제 Action이 호출될 때까지 지연 실행됩니다.
- **DAG 최적화**: Spark는 변환 과정을 DAG(Directed Acyclic Graph)로 구성하여 stage 단위로 최적화된 실행 계획을 수립합니다.

Spark UI(http://localhost:4040)에서 실행된 애플리케이션 클릭 → **"Jobs"** → **"DAG Visualization"** 클릭 시 DAG 그래프를 확인할 수 있습니다.

📸 DAG 시각화 예시:

![DAG Screenshot](screenshot/dag_screenshot1.png)

---

## 📈 주요 분석 결과

### 🚕 1. 일별 운행 건수 추이
- 주중보다 금요일과 토요일에 운행량이 증가.
- 월말로 갈수록 점진적으로 감소하는 경향 존재.

### 💰 2. 수익 분석
- **Total Revenue**는 주말보다 평일에 더 높은 경향.
- 요일별로 평균 수익은 **수요일과 목요일**이 가장 높음.

### 🌦 3. 날씨(기온, 강수량)와 수요의 관계
- **기온이 높을수록 운행량 증가** 경향 보임 (양의 상관관계).
- **강수량**이 클수록 운행 수가 감소하는 경향 존재.

### 🕒 4. 시간대별 분석
- 출근 시간(8시), 퇴근 시간(18시)에 수요 집중.
- 새벽~오전 시간대는 전체적으로 수요가 낮음.

---

## 🔍 추가 분석 및 개선점

- 특정 요일(예: 6월 7일, 6월 14일)에 운행량이 급증 → **이벤트/공휴일 데이터와 결합** 필요.
- 요일별/날짜별 이동 거리 급증의 원인은 현재 데이터만으로 명확히 파악 어려움 → **Zone 정보 또는 이벤트 연동 필요**
- 강수량 0인 날이 많아 상관계수 분석보다는 **비 오는 날과 안 오는 날 간 비교 분석**이 더 적합할 수 있음.

---

## 📌 참고 데이터 출처

- [NYC TLC Trip Record Data (2025-06)](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page)
- [Visual Crossing Weather](https://www.visualcrossing.com/)
- [NYC Taxi Zone Lookup Table](https://www1.nyc.gov/assets/tlc/downloads/pdf/taxi_zone_lookup.csv)
