#!/usr/bin/env python3
import sys
import csv

# 감성 레이블 매핑 (target 값 → 텍스트)
label_map = {
    '0': 'negative',
    '2': 'neutral',
    '4': 'positive'
}

# 입력은 CSV 포맷, 쉼표로 구분되며 일부 필드는 인용부호로 감싸짐
reader = csv.reader(sys.stdin)

for row in reader:
    if len(row) != 6:
        continue  # 형식이 잘못된 행은 건너뜀
    target = row[0].strip()
    sentiment = label_map.get(target)
    if sentiment:
        print(f"{sentiment}\t1")
