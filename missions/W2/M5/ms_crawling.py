import requests
from bs4 import BeautifulSoup
from datetime import datetime
import csv
import os

# 저장 폴더
output_dir = "output"
os.makedirs(output_dir, exist_ok=True)

# 타겟 URL
url = "https://learn.microsoft.com/ko-kr/answers/tags/1114/windows-home-windows-10-platform-settings?orderby=updatedat&page=1"
headers = {
    "User-Agent": "Mozilla/5.0"
}

# 페이지 요청
response = requests.get(url, headers=headers)
response.encoding = 'utf-8' # 인코딩 명시

if response.status_code != 200:
    print("page request failed:", response.status_code)
    exit()

# HTML 파싱
soup = BeautifulSoup(response.text, "html.parser")

# 태그 수집
tag_heading = soup.select_one("#tagHeading")
tag_text = tag_heading.get_text(strip=True) if tag_heading else "no tag heading"

# 날짜 수집
date_tags = soup.select("local-time")
date_objects = []

for tag in date_tags:
    dt_str = tag.get("datetime")
    try:
        dt_obj = datetime.fromisoformat(dt_str.replace("Z", "+00:00"))  # UTC 보정
    except Exception:
        dt_obj = None
    date_objects.append(dt_obj)

# 모든 질문 블록 탐색
question_blocks = soup.select("div.column.is-9-desktop.is-12-tablet > div > div")

# 결과 저장 리스트
results = []

for idx, block in enumerate(question_blocks):
    title_tag = block.select_one("h2 > a")
    summary_tag = block.select_one("p")

    if title_tag and summary_tag:
        title = title_tag.get_text(strip=True)
        summary = summary_tag.get_text(strip=True)
        date = date_objects[idx] if idx < len(date_objects) else None

        results.append({
            "title": title,
            "summary": summary,
            "date": date  # datetime 객체
        })

# ✅ CSV 파일 저장
csv_file = os.path.join(output_dir, "questions.csv")
with open(csv_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["title", "summary", "date"])  # 헤더
    for item in results:
        date_str = item["date"].strftime("%Y-%m-%d %H:%M:%S") if item["date"] else ""
        writer.writerow([item["title"], item["summary"], date_str])

# ✅ 태그 텍스트 파일 저장
tag_file = os.path.join(output_dir, "tag.txt")
with open(tag_file, "w", encoding="utf-8") as f:
    f.write(tag_text)

print("requests.csv and tag.txt files have been saved in the output directory.")

# ✅ 저장된 CSV 파일 불러와서 출력
print("\n CSV file contents:")

with open(csv_file, "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    for row_idx, row in enumerate(reader):
        if row_idx == 0:
            print(f"\n📝 Column: {row}")
        else:
            print(f"[{row_idx}] Title: {row[0]}")
            print(f"    Summary: {row[1]}")
            print(f"    Date: {row[2]}\n")

