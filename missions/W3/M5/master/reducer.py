#!/usr/bin/env python3
import sys

# 현재 처리 중인 영화 ID, 누적 평점, 평점 개수
current_movie = None
total_rating = 0.0
count = 0

# 표준 입력에서 한 줄씩 읽기
for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    try:
        movie_id, rating = line.split('\t')
        rating = float(rating)
    except ValueError:
        continue

    # 이전 영화 ID와 같으면 누적 계산
    if current_movie == movie_id:
        total_rating += rating
        count += 1
    else:
        # 다른 영화 ID가 나오면 이전 영화의 평균을 출력
        if current_movie:
            avg = total_rating / count
            print(f"{current_movie}\t{avg:.2f}")

        # 현재 영화 ID 초기화
        current_movie = movie_id
        total_rating = rating
        count = 1

# 마지막 영화에 대한 평균 출력(for 루프에서 출력되지 못했으므로)
if current_movie:
    avg = total_rating / count
    print(f"{current_movie}\t{avg:.2f}")
