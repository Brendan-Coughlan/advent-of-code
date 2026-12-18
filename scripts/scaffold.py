import argparse
from pathlib import Path
from string import Template
from datetime import date

ROOT_DIR = Path(__file__).resolve().parents[1]
TEMPLATE_PATH = ROOT_DIR / "scripts" / "templates" / "solution.py.template"


def validate_date(year: int, day: int) -> None:
    if year < 2015 or year > date.today().year:
        raise ValueError(f"Year must be between 2015 and {date.today().year}")

    max_day = 25 if year < 2025 else 12

    if not 1 <= day <= max_day:
        raise ValueError(f"Day must be between 1 and {max_day} for {year}.")


def create_solution(year: int, day: int) -> Path:
    day_dir = ROOT_DIR / str(year) / f"day{day:02d}"
    day_dir.mkdir(parents=True, exist_ok=True)

    solution_path = day_dir / "solution.py"

    if not solution_path.exists():
        template = Template(TEMPLATE_PATH.read_text(encoding="utf-8"))

        solution = template.substitute(year=year, day=day)

        solution_path.write_text(solution, encoding="utf-8")
        print(f"Created {solution_path.relative_to(ROOT_DIR)}")
    else:
        print(f"{solution_path.relative_to(ROOT_DIR)} already exists.")

    for filename in ["input.txt", "example.txt"]:
        filepath = day_dir / filename

        if not filepath.exists():
            filepath.touch()
            print(f"Created: {filepath.relative_to(ROOT_DIR)}")

    return day_dir


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Create a new Advent of Code solution."
    )

    parser.add_argument("-y", "--year", type=int, help="Puzzle year")
    parser.add_argument("-d", "--day", type=int, help="Puzzle day")

    args = parser.parse_args()

    try:
        validate_date(args.year, args.day)
        create_solution(args.year, args.day)
    except ValueError as e:
        parser.error(str(e))


if __name__ == "__main__":
    main()