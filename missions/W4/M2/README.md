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

## 프로젝트 구조

```
W4M2/
├── app/
│   ├── clean_tripdata.py              # 이상치, 결측치 처리 및 저장
│   ├── filter_manhattan.py            # 맨해튼 지역 필터링 및 요일/시간 추출
│   ├── compute_trip_metrics.py        # 평균 거리/시간, 요일별 통계 계산
│   └── analyze_weather_correlation.py # 택시 데이터와 날씨 데이터를 조인한 최종 데이터 추출
│
├── data/
│   ├── input/
│   │   ├── original/                  # 원본 데이터
│   │   │   ├── yellow_tripdata_2025-06.parquet
│   │   │   ├── taxi_zone_lookup.csv
│   │   │   └── manhattan_weather_2025-06.csv
│   │   ├── processed/                 # 정제된 데이터
│   │   └── advanced/                  # 맨해튼 + 요일/시간 컬럼 추가된 데이터
│   └── output/                        # 분석 결과 CSV 및 시각화 결과
│
├── notebooks/
│   └── visualize_results.ipynb       # 최종 분석 결과 시각화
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

1. Spark 클러스터를 실행합니다:

```bash
docker-compose up -d --build
docker ps
```

2. 데이터 전처리를 수행합니다:

```bash
bash scripts/submit-preprocess.sh
ls data/input/processed/yellow_tripdata_2025-06.cleaned.csv/
```

3. 맨해튼 지역 필터링 및 요일/시간 컬럼 추가:

```bash
bash scripts/submit-filter.sh
ls data/input/advanced/yellow_tripdata_2025-06.manhattan.weekday.csv/
```
- 실행 결과  
    - yellow_tripdata_2025-06.manhattan.weekday.csv 파일 최종 column
        - tpep_pickup_datetime(승차 시간 datetime), weekday(승차 요일), hour(승차 시간 hour), "trip_duration_min(하차 시간 - 승차 시간)", "trip_distance(운행 거리)", "total_amount(총 요금)"  

4. 요일별/시간별 지표 계산:

```bash
bash scripts/submit-analyze.sh
```

5. 택시 데이터와 날씨 데이터 조인:

```bash
bash scripts/submit-weather-analysis.sh
```

6. 최종 결과물 확인:

```bash
ls data/output/
```

7. 작업 종료:

```bash
docker-compose down
```

## 결과 예시 (해석 요약)

- **시간대별 운행 분포**  
<img src="data/output/hourly_trip_distribution.png" alt="시간대별 운행 분포" width="600"/>  
각 요일별로 시간대별 출발 건수 분포를 시각적으로 확인할 수 있습니다. 이를 참고하여 수요가 집중되는 시간에 맞춰 운행 전략을 세울 수 있습니다.
- **혼잡 시간대 분석**  
<img src="data/output/weekday_hourly_heatmap.png" alt="요일별·시간대별 출발 건수 히트맵" width="600"/>
출발 건수가 집중된 시간대(예: 오후 6시~7시)를 시각화하여, 수요 집중 구간을 파악할 수 있습니다.  
    -  이미지를 통해 요일별·시간대별 출발 건수의 패턴을 한눈에 확인할 수 있습니다.
    - 📌 특히 **월요일은 운행 시간, 거리 모두 적으므로 휴일을 하루 정해야 한다면 월요일을 휴일로 정하는 것이 좋습니다.**
- **날씨 상관관계 분석**
<img src="data/output/weather_trip_visualization.png" alt="날씨와 운행 수요 시각화" width="600"/>  
<img src="data/output/weather_trip_correlation.png" alt="날씨와 운행 수요 상관관계" width="600"/>  
기온이 낮거나 비가 오는 날에는 택시 이용이 증가하는 경향이 있으며, 미미하지만 통계적으로 유의미한 상관계수를 확인할 수 있습니다. 예를 들어, 기온과 운행 수요 간에 음의 상관관계가 관찰되었으며, 강수량이 증가할수록 출발 건수가 늘어나는 경향이 있었습니다.  
이미지를 통해 날씨(기온, 강수량)와 택시 운행 수요 간의 상관관계를 시각적으로 확인할 수 있습니다.
    - 이러한 분석을 통해 날씨에 따른 운행 전략을 세우는 데 참고할 수 있습니다.

---

📁 추가 활용 방안: 추후 다양한 기간, 지역, 택시 유형으로 확장 가능하며, 수요 예측 모델링의 기초 자료로 활용할 수 있습니다.

## 데이터 출처

- [TLC Trip Record Data](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page) (yellow taxi)
- [Visual Crossing Weather Data](https://www.visualcrossing.com/)

