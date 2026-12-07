#!/usr/bin/env python3

from functools import reduce
from sys import stdin

if __name__ == "__main__":
    ids_count = {}
    while line := stdin.readline():
        id = int(line)
        ids_count[id] = ids_count.get(id, 0) + 1

    min = reduce(lambda acc, item: acc * item[0], sorted(ids_count.items(), key=lambda item: item[1])[:3], 1)
    max = reduce(lambda acc, item: acc * item[0], sorted(ids_count.items(), key=lambda item: item[1], reverse=True)[:3], 1)

    print("Min:", min)
    print("Max:", max)
