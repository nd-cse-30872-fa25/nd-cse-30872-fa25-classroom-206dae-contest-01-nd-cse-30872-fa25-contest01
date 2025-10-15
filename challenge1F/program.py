#!/usr/bin/env python3

import sys

scores = [2, 3, 7]

def find_ways(target, start, current, results):
    if target == 0:
        results.append(list(current))
        return
    for i in range(start, len(scores)):
        if scores[i] <= target:
            current.append(scores[i])
            find_ways(target - scores[i], i, current, results)
            current.pop()

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    n = int(line)
    results = []
    find_ways(n, 0, [], results)

    if len(results) == 0:
        print(f"There are 0 ways to achieve a score of {n}:")
    elif len(results) == 1:
        print(f"There is 1 way to achieve a score of {n}:")
        print(*results[0])
    else:
        print(f"There are {len(results)} ways to achieve a score of {n}:")
        for way in results:
            print(*way)
