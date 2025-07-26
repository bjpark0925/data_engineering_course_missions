#!/usr/bin/env python3
import sys

count_by_sentiment = {}

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    parts = line.split('\t')
    if len(parts) != 2:
        continue

    sentiment, count_str = parts

    try:
        count = int(count_str)
    except ValueError:
        continue

    if sentiment in count_by_sentiment:
        count_by_sentiment[sentiment] += count
    else:
        count_by_sentiment[sentiment] = count

for sentiment, total in count_by_sentiment.items():
    print(f"{sentiment}\t{total}")
