import requests # 웹 페이지 요청
from bs4 import BeautifulSoup # HTML 파싱
import re
import pandas as pd
import json
from datetime import datetime
import sqlite3

# 첫 로그 기록 함수
def write_first_log(message, logfile="etl_project_with_sql_log.txt"):
    now = datetime.now().strftime("%Y-%B-%d-%H-%M-%S")
    log_entry = f"{now}, {message}\n"
    with open(f"{logfile}", "a", encoding="utf-8") as log_file:
        log_file.write("-"*52 + "\n")
        log_file.write(log_entry)
        log_file.write("-"*52 + "\n")

# 로그 기록 함수
def write_log(message, logfile="etl_project_with_sql_log.txt"):
    # 시간은 'Year-Monthname-Day-Hour-Minute-Second' 포맷
    now = datetime.now().strftime("%Y-%B-%d-%H-%M-%S")
    log_entry = f"{now}, {message}\n"
    with open(f"{logfile}", "a", encoding="utf-8") as log_file:
        log_file.write(log_entry)

# HTML 문서를 BeautifulSoup 객체로 반환
def fetch_gdp_table(url):
    write_log("HTML fetch 시작")
    response = requests.get(url) # 웹 페이지 요청
    soup = BeautifulSoup(response.text, 'html.parser') # HTML 파싱
    write_log("HTML fetch 완료")
    return soup

# IMF GDP 테이블을 찾아 국가별 데이터를 DataFrame으로 파싱
def parse_imf_gdp_table(soup):
    write_log("IMF GDP 테이블 파싱 시작")
    tables = soup.find_all("table", {"class": "wikitable"}) # 모든 위키테이블 찾기
    for table in tables:
        header = table.find("tr")
        if header and "IMF" in header.text: # IMF 데이터가 포함된 테이블 식별
            rows = table.find_all("tr")[1:] # 헤더 제외한 모든 행 가져오기
            data = []
            for row in rows:
                cols = row.find_all(["td", "th"]) # 열 추출
                if len(cols) >= 3:
                    country = cols[0].text.strip() # 국가명
                    if country.lower() == "world": # 전세계 GDP 총합인 World는 제외
                        continue

                    gdp = cols[1].text.strip().replace(",", "").replace("−", "-")
                    year = cols[2].text.strip() # 연도 정보
                    year = re.search(r'\d{4}', year) # 연도에서 숫자만 추출
                    if year:
                        year = int(year.group(0)) # 연도를 정수로 변환
                    else:
                        continue

                    try:
                        gdp = float(gdp) # 숫자 변환
                        data.append({
                            "Country": country,
                            "GDP_Million_USD": gdp,
                            "Year": year
                        })
                    except ValueError:
                        continue # 값이 숫자가 아니면 건너뛰기
            write_log("IMF GDP 테이블 파싱 완료")
            return pd.DataFrame(data) # 결과를 DataFrame으로 반환
    raise ValueError("IMF GDP 테이블을 찾을 수 없습니다.") # 적절한 테이블이 없을 경우 예외 발생

# GDP 단위를 Million → Billion으로 변환하고 Region 추가
def convert_and_add_region(df, region_map_file="region_map.json"): # region 추가
    write_log("Transform 및 Region 추가 시작")
    df["GDP_Billion_USD"] = df["GDP_Million_USD"] / 1000 # 단위 변환
    df = df.round({"GDP_Billion_USD": 2}) # 소수점 2자리 반올림
    df = df.drop(columns=["GDP_Million_USD"]) # 원본 열 제거

    with open(region_map_file, "r", encoding="utf-8") as f:
        region_map = json.load(f)
    df["Region"] = df["Country"].map(region_map).fillna("Other") # 매핑되지 않은 국가는 'Other' 처리
    write_log("Transform 및 Region 추가 완료")
    return df

# DataFrame을 DB 파일로 저장
def save_to_database(df, db_name="World_Economies.db", table_name="Countries_by_GDP"):
    write_log(f"{db_name} SQLite 데이터베이스 저장 시작")
    conn = sqlite3.connect(db_name) # SQLite 데이터베이스 연결
    cursor = conn.cursor()
    cursor.execute(f"""
        CREATE TABLE IF NOT EXISTS {table_name} (
            Country TEXT PRIMARY KEY,
            GDP_Billion_USD REAL,
            Year TEXT,
            Region TEXT
        )
    """) # 테이블 생성 (존재하지 않는 경우)
    cursor.execute(f"DELETE FROM {table_name}") # 기존 데이터 삭제
    df.to_sql(table_name, conn, if_exists='append', index=False) # DataFrame을 테이블에 저장
    conn.commit() # 변경사항 저장
    conn.close() # 연결 종료
    write_log(f"{db_name} SQLite 데이터베이스 저장 완료")

# GDP가 높은 국가와 지역별 평균 GDP 요약 정보를 출력
def display_summary_with_sql(db_name="World_Economies.db", table_name="Countries_by_GDP"):
    conn = sqlite3.connect(db_name) # SQLite 데이터베이스 연결
    cursor = conn.cursor()
    
    write_log("GDP가 100B USD 이상인 국가 출력 시작")
    #print("GDP가 100B USD 이상인 국가:")
    print("\nCountries with GDP above 100B USD:")
    cursor.execute(f"""
        SELECT Country, GDP_Billion_USD
        FROM {table_name}
        WHERE GDP_Billion_USD >= 100
        ORDER BY GDP_Billion_USD DESC
    """)
    for row in cursor.fetchall():
        print(f"{row[0]}: {row[1]} Billion USD")
    write_log("GDP가 100B USD 이상인 국가 출력 완료")

    write_log("Region별 상위 5개국 평균 GDP 출력 시작")
    print("\nAverage GDP of the top 5 countries by Region:")
    query = f"""
        SELECT Region, ROUND(AVG(GDP_Billion_USD), 2) AS Avg_Top5_GDP
        FROM (
            SELECT Region, GDP_Billion_USD,
                     ROW_NUMBER() OVER (PARTITION BY Region ORDER BY GDP_Billion_USD DESC) AS Rank
            FROM {table_name}
        )
        WHERE Rank <= 5
        GROUP BY Region
        ORDER BY Avg_Top5_GDP DESC
    """
    cursor.execute(query)
    for row in cursor.fetchall():
        print(row)
    
    conn.close() # 연결 종료
    write_log("Region별 상위 5개국 평균 GDP 출력 완료")

def main():
    write_first_log("With SQL Code Execution")
    write_log("ETL 전체 작업 시작")
    # Extract
    url = "https://en.wikipedia.org/wiki/List_of_countries_by_GDP_(nominal)"
    soup = fetch_gdp_table(url)
    df = parse_imf_gdp_table(soup)
    # Transform
    df = convert_and_add_region(df)
    # Load
    save_to_database(df)
    display_summary_with_sql()
    write_log("ETL 전체 작업 완료")

if __name__ == "__main__":
    main()
