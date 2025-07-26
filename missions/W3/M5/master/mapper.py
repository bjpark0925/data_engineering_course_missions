#!/usr/bin/env python3
import sys
import csv

# CSV 형식으로 표준 입력에서 데이터 읽기
reader = csv.reader(sys.stdin)

# ratings.csv 컬럼 구조: userId,movieId,rating,timestamp
# 여기서 movieId와 rating만 사용
for row in reader:
    # 빈 줄 또는 헤더 행('userId,...')은 건너뛰기
    if (not row) or (row[0] == 'userId'):
        continue

    # 필드 개수가 부족한 경우 건너뛰기
    if len(row) < 3:
        continue

    movie_id = row[1]
    rating = row[2]

    # rating 값이 숫자가 아닌 경우 건너뛰기
    try:
        float_rating = float(rating)
    except ValueError:
        continue

    # 영화 ID와 평점을 탭으로 구분해 출력
    # 예: "296\t5.0"
    print(f"{movie_id}\t{float_rating}")
