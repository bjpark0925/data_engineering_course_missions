#!/usr/bin/env python3
import sys
import re

for line in sys.stdin:
    # 소문자로 변환하고 특수문자 제거 (단어만 추출)
    words = re.findall(r'\b[a-z]+\b', line.lower())
    for word in words:
        print(f"{word}\t1")
