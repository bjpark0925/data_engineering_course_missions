# W4M2 - Apache Spark를 활용한 NYC TLC 운행 기록 분석

## 프로젝트 개요

이 프로젝트는 뉴욕시 Yellow Taxi의 운행 데이터를 분석하여, 택시 기사(개인 사업자)나 운수업체 운영자(법인)의 입장에서 유용한 인사이트를 제공하는 것을 목표로 합니다. 분석 결과를 바탕으로, 언제 운행을 시작하고 쉬는 것이 효율적일지 판단할 수 있도록 돕습니다.

특히 다음과 같은 현실적인 고민을 반영합니다:

- 택시 기사들은 하루하루 ‘운’에 따라 수입이 달라지는 구조 속에서 운행 전략을 세워야 합니다.
- 승객을 기다리기보다는 플랫폼 호출에 의존할 수 있지만, 호출 수수료로 30% 가까이를 지불해야 하는 부담이 있으므로, 택시 기사들은 콜에만 의존하지 않습니다. ([관련 기사](https://www.hani.co.kr/arti/opinion/column/1181578.html))

따라서, **혼잡 시간대**와 **날씨 조건**에 따른 택시 수요를 파악해, 운행 효율을 극대화할 수 있는 **운행 전략 수립**을 목표로 합니다.  
- 여기서 효율적인 운행이란?
    - 택시를 적게 운행해도, 승객을 많이 태울 수 있는 운행

또한, 분석 범위를 뉴욕시 전체가 아닌 **맨해튼 지역**으로, 여러 택시 종류 중 **Yellow Taxi** 한정한 이유는 다음과 같습니다:

- 전국 단위보다 지역 단위 분석이 실질적이기 때문입니다.
- Yellow Taxi의 중심 운행 지역이 맨해튼에 집중되어 있기 때문입니다.

단순한 전체 평균 거리/시간 분석은 실질적인 전략 수립에 큰 도움이 되지 않기 때문에, **요일 단위로 데이터를 묶어 평균 운행 거리/시간 및 출발 건수를 분석**하였습니다.

또한, 날씨 데이터와 조합하여 운행 수요와의 상관관계를 분석하였습니다.

---

✅ **추가 구현 사항**  
- **분석 기간 확장**: 2025년 1월과 6월의 데이터를 동시 분석  
- **지역 확장**: 맨해튼(Manhattan)뿐 아니라 전체 지역(Whole) 데이터도 분석  
- **폴더 구조 정비**: 월별, 지역별 결과물이 구분되어 저장되도록 자동화  
- **시각화 확장**: 월별 비교, 날씨 변수별(trip_count vs temp/precip/humidity) 산점도 시각화 포함

## 프로젝트 구조

```
W4M2/
├── app/
│   ├── preprocess_taxi_data.py         # 이상치, 결측치 처리 및 저장 (월별 자동 처리)
│   ├── filter_manhattan.py             # 맨해튼 지역 필터링
│   ├── filter_whole.py                 # 전체 지역 유지, 요일/시간 컬럼 추가
│   ├── analyze_metrics.py              # 평균 거리/시간, 요일별/시간별 지표 계산
│   └── analyze_weather_correlation.py  # 택시 데이터와 날씨 데이터를 조인
│
├── data/
│   ├── input/
│   │   ├── original/                   # 원본 데이터
│   │   │   ├── yellow_tripdata_2025-01.parquet
│   │   │   ├── yellow_tripdata_2025-06.parquet
│   │   │   └── manhattan_weather_2025-01.csv, manhattan_weather_2025-06.csv
│   │   ├── processed/                 # 월별 정제된 데이터
│   │   │   └── 2025-01/, 2025-06/
│   │   └── advanced/                  # 지역별/월별로 정리된 전처리 데이터
│   │       └── manhattan/2025-01/, ...
│   │       └── whole/2025-01/, ...
│   └── output/                        # 결과 CSV 및 시각화
│       └── manhattan/2025-01/, ...
│       └── whole/2025-01/, ...
│
├── notebooks/
│   ├── visualize_results.ipynb        # 단일 분석
│   └── visualize_results_expanded.ipynb # 월별/지역별 비교 및 날씨 시각화 확장
│
├── scripts/
│   ├── submit-preprocess.sh
│   ├── submit-filter.sh
│   ├── submit-analyze.sh
│   └── submit-weather-analysis.sh
│
└── README.md
```

## 실행 방법

1. Spark 클러스터 실행:

```bash
docker-compose up -d --build
```

2. 데이터 전처리 (1월, 6월 모두 자동 처리):

```bash
bash scripts/submit-preprocess.sh
```

3. 지역별 전처리 (맨해튼, 전체):

```bash
bash scripts/submit-filter.sh
```

4. 분석 지표 계산 (지역별 + 월별 자동 처리):

```bash
bash scripts/submit-analyze.sh
```

5. 날씨 데이터와 조인 (맨해튼 + 월별):

```bash
bash scripts/submit-weather-analysis.sh
```

6. 결과 확인:

```bash
ls data/output/
```

7. 분석 결과 시각화:

- `notebooks/visualize_results_expanded.ipynb` 실행  
- 지역별/월별 평균 거리, 시간, 요일별 차이, 혼잡 시간대, 날씨 요인별 상관관계까지 포함

8. 종료:

```bash
docker-compose down
```

## 결과 예시

### 요일별/시간대별 운행 분석 (2025년 1월 & 6월, 전체 vs 맨해튼 비교)

- 월별, 지역별로 평균 운행 거리 및 시간 분석
- 요일별 운행 효율 차이 확인 가능
- 혼잡 시간대 시각화 (히트맵)

### 날씨 상관관계 분석

- 맨해튼에 한정해 날씨 데이터와 조인
- `temp_c`, `precip`, `humidity` 각 변수와 `trip_count` 간의 상관관계 및 산점도 시각화 수행
- 상관계수 시각화 포함

---

# 결과 중 유의미한 데이터

### **혼잡 시간대 분석**
출발 건수가 집중된 시간대(예: 오후 6시~7시)를 시각화하여, 수요 집중 구간을 파악할 수 있습니다.  

- 이미지를 통해 요일별·시간대별 출발 건수의 패턴을 한눈에 확인할 수 있습니다.
- 📌 특히 **월요일은 운행 시간, 거리 모두 적으므로 휴일을 하루 정해야 한다면 월요일을 휴일로 정하는 것이 좋습니다.**

## 데이터 출처

- [TLC Trip Record Data](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page)
- [Visual Crossing Weather Data](https://www.visualcrossing.com/)
