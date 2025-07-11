# ETL 프로세스 구현
1. Extract: IMF 국가별 GDP "https://en.wikipedia.org/wiki/List_of_countries_by_GDP_(nominal)" 웹 크롤링
2. Transform: GDP 단위를 Million에서 Billion으로 변환하고 Region 추가
3. Load: DataFrame을 DB 파일로 저장
4. 화면 출력: GDP가 100B USD 이상인 국가, Region별 상위 5개국 평균 GDP 출력

## 파일 종류
### etl_project_gdp
etl_project_gdp.py: 메인 파일  
etl_project_log.txt: 처리 과정 기록 로그 파일  
Countries_by_GDP.json: 추출한 GDP 정보 기록  
Countries_by_GDP_Region.json: Countries_by_GDP.json에 Region 정보 추가한 최종 테이블
region_map.json: Country와 Region을 매핑한 정보  
visualize_results.ipynb: 화면 출력 부분을 시각화한 ipynb 파일  
### etl_project_gdp_with_sql
etl_project_gdp_with_sql.py: with sql 메인 파일  
etl_project_with_sql_log.txt: with sql 처리 과정 기록 로그 파일  
World_Economies.db: 추출한 GDP 정보 저장 db파일  
region_map.json: Country와 Region을 매핑한 정보  