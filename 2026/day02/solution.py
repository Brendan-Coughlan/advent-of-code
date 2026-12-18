"""Advent of Code 2026 - Day 2."""

from pathlib import Path


def parse_input(raw: str):
    return raw.strip().replace("\n", "")


def part1(data):
    WAYPOINTS = ["r", "o", "y", "g", "b", "v"]
    
    position = 0
    
    index = 0
    next_waypoint = data[index]

    while True:
        if WAYPOINTS[position % len(WAYPOINTS)] == next_waypoint:
            if index == len(data) - 1:
                return position

            index += 1
            next_waypoint = data[index]

        position += 1


def part2(data):
    raise NotImplementedError


def main() -> None:
    raw = Path(__file__).with_name("example.txt").read_text(encoding="utf-8")
    data = parse_input(raw)

    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()