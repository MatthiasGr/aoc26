#!/usr/bin/env python3

from sys import stdin


def find_prefix(bc_string: str) -> str:
    buffer = bytearray(bc_string.encode("ascii"))
    prefix_len = 1

    i = 0
    while i < len(buffer):
        c = buffer[i]
        if c == ord("?"):
            i += 1
            continue

        prefix_off = i % prefix_len
        if buffer[prefix_off] == c:
            i += 1
        elif buffer[prefix_off] == ord("?"):
            buffer[prefix_off] = c
            i += 1
        else:
            i = prefix_len
            prefix_len += 1
            buffer = bytearray(bc_string.encode("ascii"))
    return buffer[:prefix_len].decode("ascii").replace("?", "r")

if __name__ == "__main__":
    count = 0
    acc = ""
    while line := stdin.readline():
        acc += line.rstrip()
        prefix = find_prefix(line.rstrip())
        count += len(prefix)
    print("Minimum instruction count:", count)
    print("Cumulative instruction count", len(find_prefix(acc)))
