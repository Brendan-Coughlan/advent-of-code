"""Advent of Code 2026 - Day 1."""

from pathlib import Path


def parse_input(raw: str):
    return raw.strip().splitlines()


def part1(data):
    # Get the frequency of each id in the data
    frequency_list = {}
    for id in data:
        frequency_list[int(id)] = frequency_list.get(int(id), 0) + 1

    # Get the three most frequent ids in the data
    most_frequent_ids = sorted(frequency_list, key=frequency_list.get, reverse=True)[:3]

    # Get the product of the most frequent ids
    value = 1
    for id in most_frequent_ids:
        value *= id

    return value

def part2(data):
    # Get the frequency of each id in the data
    frequency_list = {}
    for id in data:
        frequency_list[int(id)] = frequency_list.get(int(id), 0) + 1

    # Get the three least frequent ids in the data
    least_frequent_ids = sorted(frequency_list, key=frequency_list.get, reverse=True)[-3:]

    # Get the product of the least frequent ids
    value = 1
    for id in least_frequent_ids:
        value *= id

    return value


def main() -> None:
    raw = Path(__file__).with_name("input.txt").read_text(encoding="utf-8")
    data = parse_input(raw)

    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()