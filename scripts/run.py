import argparse
import importlib.util
import sys

from pathlib import Path
from types import ModuleType


ROOT_DIR = Path(__file__).resolve().parents[1]


def load_solution(year: int, day: int) -> ModuleType:
    solution_path = ROOT_DIR / str(year) / f"day{day:02d}" / "solution.py"

    if not solution_path.is_file():
        raise FileNotFoundError(f"Solution not found for year {year}, day {day}.")

    module_name = f"aoc_{year}{day:02d}"

    spec = importlib.util.spec_from_file_location(module_name, solution_path)
    
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load module for year {year}, day {day}.")

    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)

    return module


def load_input(year: int, day: int, filename: str = "input.txt") -> str:
    input_path = ROOT_DIR / str(year) / f"day{day:02d}" / filename

    if not input_path.is_file():
        raise FileNotFoundError(f"Input not found for year {year}, day {day}, file {filename}.")

    return input_path.read_text(encoding="utf-8")


def run_solution(solution: ModuleType, raw: str, part: int | None = None) -> None:
    parts = (1, 2) if part is None else (part,)

    for number in parts:
        try:
            data = solution.parse_input(raw)
            solve = getattr(solution, f"part{number}")
            result = solve(data)

            print(f"Part {number}: {result}")
        except NotImplementedError:
            print(f"Part {number}: Not implemented.")
        except Exception as e:
            print(f"Part {number}: Error occurred - {e}")

def main() -> None:
    parser = argparse.ArgumentParser(description="Run Advent of Code solutions.")

    parser.add_argument("year", type=int)
    parser.add_argument("day", type=int)

    parser.add_argument("--part", type=int, choices=[1, 2], help="Specify which part to run.")

    input_group = parser.add_mutually_exclusive_group()

    input_group.add_argument("--input", default="input.txt", help="Use a custom input file.")
    input_group.add_argument("--example", action="store_true", help="Use the example.txt file.")

    args = parser.parse_args()

    filename = "example.txt" if args.example else args.input

    try:
        solution = load_solution(args.year, args.day)
        raw = load_input(args.year, args.day, filename)

        print(f"Advent of Code {args.year} - Day {args.day:02d}")
        print(f"Input: {filename}")
        print("-" * 40)

        run_solution(solution, raw, args.part)
    except (FileNotFoundError, ImportError) as error:
        parser.exit(1, f"Error: {error}\n")


if __name__ == "__main__":
    main()