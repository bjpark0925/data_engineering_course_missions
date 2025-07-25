#!/usr/bin/env python3
import sys
from collections import defaultdict

# 모든 단어의 카운트를 저장할 딕셔너리
word_count = defaultdict(int)

# 표준 입력에서 단어와 개수를 읽어와 누적
for line in sys.stdin:
    word, count = line.strip().split('\t')
    word_count[word] += int(count)

# 단어를 빈도 기준으로 내림차순 정렬 후 출력
for word, count in sorted(word_count.items(), key=lambda x: x[1], reverse=True):
    print(f"{word}\t{count}")
