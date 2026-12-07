#!/usr/bin/env python3

from sys import stdin

WAYPOINTS = "roygbv"

def run_program(program: str) -> int:
    current_waypoint = "r"
    current_offset = 0
    distance = 0

    for step in program:
        offset = WAYPOINTS.index(step)
        if offset < 0:
            raise ValueError(f"Step {step} is invalid")

        distance += offset - current_offset
        # We've wrapped around, so we have to add 6 for the next segment
        if current_offset >= offset:
            distance += 6
        current_waypoint = step
        current_offset = offset

    return distance

def rearrange(program: str) -> str:
    return "".join(sorted(program, key=lambda step: 0 if step == "r" else 6 - WAYPOINTS.index(step)))

if __name__ == "__main__":
    program = stdin.readline().rstrip()

    print("distance:", run_program(program))
    print("maximum distance:", run_program(rearrange(program)))
