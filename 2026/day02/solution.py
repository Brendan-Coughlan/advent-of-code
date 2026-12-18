"""Advent of Code 2026 - Day 2."""

from pathlib import Path


def parse_input(raw: str):
    return raw.strip()


def part1(data):
    raise NotImplementedError


def part2(data):
    raise NotImplementedError


def main() -> None:
    raw = Path(__file__).with_name("input.txt").read_text(encoding="utf-8")
    data = parse_input(raw)

    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()