import requests
from bs4 import BeautifulSoup
'''
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
'''

# 타겟 URL
url = "https://learn.microsoft.com/ko-kr/answers/tags/1114/windows-home-windows-10-platform-settings?orderby=updatedat&page=1"
headers = {
    "User-Agent": "Mozilla/5.0"
}

# 페이지 요청
response = requests.get(url, headers=headers)
response.encoding = 'utf-8'

if response.status_code != 200:
    print("page request failed:", response.status_code)
    exit()

# HTML 파싱
soup = BeautifulSoup(response.text, "html.parser")

# 결과 저장 리스트
results = []

# 질문 블록 반복 (div:nth-child(2), div:nth-child(3), ...)
question_blocks = soup.select("#main > div > div:nth-child(2) > div > div.column.is-9-desktop.is-12-tablet > div > div")

for block in question_blocks:
    # 제목 추출
    title_tag = block.select_one("h2 > a")
    summary_tag = block.select_one("p")

    # 조건 검사 (존재할 때만 수집)
    if title_tag and summary_tag:
        title = title_tag.get_text(strip=True)
        summary = summary_tag.get_text(strip=True)
        results.append({
            "title": title,
            "summary": summary
        })

# 결과 확인
for i, item in enumerate(results, 1):
    print(f"[{i}] title: {item['title']}")
    print(f"    summary: {item['summary']}\n")
