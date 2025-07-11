import requests # 웹 페이지 요청
from bs4 import BeautifulSoup # HTML 파싱
import re
import pandas as pd
import json
from datetime import datetime

# data와 code 분리
url = "https://en.wikipedia.org/wiki/List_of_countries_by_GDP_(nominal)"
logfile="etl_project_log.txt"
region_filename="region_map.json"
json_filename="Countries_by_GDP.json"
json_filename2="Countries_by_GDP_Region.json"

# 첫 로그 기록 함수
def write_first_log(message):
    now = datetime.now().strftime("%Y-%B-%d-%H-%M-%S")
    log_entry = f"{now}, {message}\n"
    with open(f"{logfile}", "a", encoding="utf-8") as log_file:
        log_file.write("-"*52 + "\n")
        log_file.write(log_entry)
        log_file.write("-"*52 + "\n")

# 로그 기록 함수
def write_log(message):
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

# GDP 단위를 Million → Billion으로 변환하고 내림차순 정렬
def convert_and_sort_gdp(df):
    write_log("GDP 변환 및 정렬 시작")
    df["GDP_Billion_USD"] = df["GDP_Million_USD"] / 1000 # 단위 변환
    df = df.round({"GDP_Billion_USD": 2}) # 소수점 2자리 반올림
    df = df.drop(columns=["GDP_Million_USD"]) # GDP_Million_USD 열 제거
    
    df = df.sort_values(by="GDP_Billion_USD", ascending=False).reset_index(drop=True)
    write_log("GDP 변환 및 정렬 완료")
    return df

# DataFrame을 JSON 파일로 저장
def save_to_json(df, filename):
    write_log(f"{filename} 저장 시작")
    df.to_json(filename, orient="records", indent=2)
    write_log(f"{filename} 저장 완료")

# 지역 정보 JSON을 로드
def load_region_map():
    write_log(f"{region_filename} 로드 시작")
    with open(region_filename, "r", encoding="utf-8") as f:
        data = json.load(f)
    write_log(f"{region_filename} 로드 완료")
    return data

# GDP가 높은 국가와 지역별 평균 GDP 요약 정보를 출력
def display_summary(df):
    write_log("GDP가 100B USD 이상인 국가 출력 시작")
    high_gdp = df[df["GDP_Billion_USD"] >= 100]
    #print("GDP가 100B USD 이상인 국가:")
    print("\nCountries with GDP above 100B USD:")
    print(high_gdp[["Country", "GDP_Billion_USD"]])
    write_log("GDP가 100B USD 이상인 국가 출력 완료")

    write_log("Region별 상위 5개국 평균 GDP 출력 시작")
    region_map = load_region_map()
    df["Region"] = df["Country"].map(region_map).fillna("Other") # 매핑되지 않은 국가는 'Other' 처리
    top5 = df.groupby("Region", group_keys=False).apply(lambda x: x.nlargest(5, "GDP_Billion_USD")).reset_index(drop=True)
    avg_gdp = top5.groupby("Region")["GDP_Billion_USD"].mean()
    #print("\nRegion별 상위 5개국 평균 GDP:")
    print("\nAverage GDP of the top 5 countries by Region:")
    print(avg_gdp.round(2))
    write_log("Region별 상위 5개국 평균 GDP 출력 완료")

def main():
    write_first_log("Code Execution")
    write_log("ETL 전체 작업 시작")
    # Extract
    soup = fetch_gdp_table(url)
    df = parse_imf_gdp_table(soup)
    save_to_json(df, json_filename) # 원본 데이터 저장
    # Transform
    df = convert_and_sort_gdp(df)
    display_summary(df)
    # Load
    save_to_json(df, json_filename2) # 지역 정보 추가한 최종 테이블 저장
    write_log("ETL 전체 작업 완료")

if __name__ == "__main__":
    main()
