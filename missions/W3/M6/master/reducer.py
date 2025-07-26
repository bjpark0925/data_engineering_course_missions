#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
W3M6 과제용 Reducer
- Mapper에서 전달된 (asin \t rating) 데이터를 수신
- 각 상품 ID별로 리뷰 수와 평균 평점을 계산하여 출력
- 평균 평점을 기준으로 내림차순 정렬하여 출력
- 출력 형식: asin \t 리뷰수 \t 평균평점 (소수점 둘째 자리까지)
"""

import sys
from collections import defaultdict

# 상품 ID별 평점 총합 및 개수를 저장
rating_sum = defaultdict(float)
rating_count = defaultdict(int)

for line in sys.stdin:
    # 입력 형식: asin \t rating
    parts = line.strip().split('\t')
    if len(parts) != 2:
        continue

    asin, rating_str = parts

    # 평점이 숫자인지 확인
    try:
        rating = float(rating_str)
    except ValueError:
        continue

    rating_sum[asin] += rating
    rating_count[asin] += 1

# 상품별 (asin, 리뷰 수, 평균 평점) 계산
results = []
for asin in rating_sum:
    count = rating_count[asin]
    avg = rating_sum[asin] / count
    results.append((asin, count, avg))

# 평균 평점 기준 내림차순 정렬
results.sort(key=lambda x: x[2], reverse=True)

# 출력
for asin, count, avg in results:
    print(f"{asin}\t{count}\t{avg:.2f}")
