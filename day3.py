#!/usr/bin/env python3

from sys import stdin

if __name__ == "__main__":
    trees = []
    squares = 0
    rotated_squares = 0

    for x, line in enumerate(stdin.readlines()):
        for y, space in enumerate(line):
            if space == "#":
                trees.append((x, y))

    for i in range(len(trees)):
        x, y = trees[i]
        # We essentially scan the entire space to the right and bottom of the current tree.
        # I'm sure this can be done more efficiently but here we are ;)
        candidates = ((cx, cy) for cx, cy in trees[i+1:] if cx >= x and cy > y)
        for cx, cy in candidates:
            dx = cx - x
            dy = cy - y

            # We fixed two points already, so we know where the other two points must be.
            # We only consider the square "below" this line as the one above should already be
            # covered.
            p3 = (cx + dy, cy - dx)
            p4 = (x + dy, y - dx)

            if p3 in trees and p4 in trees:
                # Equivalent to task 1 of the challenge
                if dx == 0:
                    squares += 1
                else:
                    rotated_squares += 1

    print("Number of squares:", squares)
    print("With any rotation:", squares + rotated_squares)
