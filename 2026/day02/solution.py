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
    WAYPOINTS = ["r", "o", "y", "g", "b", "v"]

    distance_covered = 0

    current_waypoint = "r"
    next_waypoint = current_waypoint if current_waypoint in data else max(data, key=WAYPOINTS.index)

    while True:
        # If the waypoint type is the same, add the number of waypoints.
        # Otherwise, get the distance to the next waypoint type.
        if current_waypoint == next_waypoint:
            distance_covered += len(WAYPOINTS)
        else:
            current_waypoint_index = WAYPOINTS.index(current_waypoint)
            next_waypoint_index = WAYPOINTS.index(next_waypoint)

            if next_waypoint_index > current_waypoint_index:
                distance_covered += next_waypoint_index - current_waypoint_index
            else:
                distance_covered += next_waypoint_index + (len(WAYPOINTS) - current_waypoint_index)

        # The robot has reached the next waypoint, remove it from program.
        data = data.replace(next_waypoint, "", 1)
        current_waypoint = next_waypoint

        # If no more waypoints in program, return the distance covered.
        if len(data) == 0:
            return distance_covered

        # If the same waypoint type is not in the program, find the next largest distance one.
        if current_waypoint not in data:
            next_waypoint = max(data, key=WAYPOINTS.index)


def main() -> None:
    raw = Path(__file__).with_name("input.txt").read_text(encoding="utf-8")
    data = parse_input(raw)

    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()