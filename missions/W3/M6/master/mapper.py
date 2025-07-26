#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
W3M6 과제용 Mapper
- Amazon Product Reviews JSONL 데이터에서
  'asin'(상품 ID)과 'rating'(평점)을 추출하여 출력
- 입력 형식: JSON Lines (.jsonl)
- 출력 형식: asin \t rating
"""

import sys
import json

for line in sys.stdin:
    # 줄 끝 개행 제거 및 공백 제거
    line = line.strip()
    if not line:
        continue

    # JSON 파싱
    try:
        review = json.loads(line)
    except json.JSONDecodeError:
        continue  # 잘못된 JSON 줄은 건너뜀

    # 필드 추출
    asin = review.get("asin")
    rating = review.get("rating")

    # 유효한 asin과 rating만 출력
    if asin and isinstance(rating, (int, float)):
        print(f"{asin}\t{rating}")
