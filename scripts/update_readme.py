import argparse
from email import parser
import re
from pathlib import Path
from datetime import date


ROOT_DIR = Path(__file__).resolve().parents[1]
ROOT_README = ROOT_DIR / "README.md"


def validate_input(year: int, day: int, part: int) -> None:
    if year < 2015 or year > date.today().year:
        raise ValueError(f"Year must be between 2015 and {date.today().year}")

    max_day = 25 if year < 2025 else 12

    if not 1 <= day <= max_day:
        raise ValueError(f"Day must be between 1 and {max_day} for {year}.")
    
    if part is not None and part not in (1, 2):
        raise ValueError("Part must be 1 or 2")


def populate_completion_score() -> None:
    root_content = ROOT_README.read_text(encoding="utf-8")
    root_lines = root_content.splitlines()

    for year in range(2015, date.today().year + 1):
        year_readme = ROOT_DIR / str(year) / "README.md"

        if not year_readme.is_file():
            continue

        year_content = year_readme.read_text(encoding="utf-8")
        year_lines = year_content.splitlines()

        completed_count = len(re.findall(r"(?<=\|) ⭐ (?=\|)", year_content))

        for i, line in enumerate(year_lines):
            if "Progress: " in line:
                year_lines[i] = re.sub(r"\d+(?=/)", str(completed_count), line, count=1)
        
        year_content = "\n".join(year_lines).strip() + "\n"
        year_readme.write_text(year_content, encoding="utf-8")

        for i, line in enumerate(root_lines):
            if line.startswith(f"| {year} |"):
                root_lines[i] = re.sub(r"\d+(?=/)", str(completed_count), line, count=1)
                break

    root_content = "\n".join(root_lines).strip() + "\n"
    ROOT_README.write_text(root_content, encoding="utf-8")


def update_completion(year: int, day: int, part: int, undo: bool = False) -> None:
    year_readme = ROOT_DIR / str(year) / "README.md"

    if not year_readme.is_file():
        raise FileNotFoundError(f"README for year {year} not found.")

    year_content = year_readme.read_text(encoding="utf-8")
    year_lines = year_content.splitlines()

    for i, line in enumerate(year_lines):
        if line.startswith(f"| {day:02d} |"):
            columns = [column.strip() for column in line.split("|")]
            columns[part + 2] = "⭐" if not undo else "☆"
            columns[5] = f"[solution]({year}/day{day:02d}/solution.py)"
            year_lines[i] = " | ".join(columns).strip()
            break

    year_content = "\n".join(year_lines).strip() + "\n"
    year_readme.write_text(year_content, encoding="utf-8")


def update_problem_name(year: int, day: int, name: str) -> None:
    year_readme = ROOT_DIR / str(year) / "README.md"

    if not year_readme.is_file():
        raise FileNotFoundError(f"README for year {year} not found.")

    year_content = year_readme.read_text(encoding="utf-8")
    year_lines = year_content.splitlines()

    for i, line in enumerate(year_lines):
        if line.startswith(f"| {day:02d} |"):
            columns = [column.strip() for column in line.split("|")]
            columns[2] = f"[{name}](https://adventofcode.com/{year}/day/{day})"
            columns[5] = f"[solution]({year}/day{day:02d}/solution.py)"
            year_lines[i] = " | ".join(columns).strip()
            break

    year_content = "\n".join(year_lines).strip() + "\n"
    year_readme.write_text(year_content, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Manage Advent of Code README files."
    )

    parser.add_argument("--year", type=int, help="Year of the challenge")
    parser.add_argument("--day", type=int, help="Day of the challenge")
    parser.add_argument("--part", type=int, choices=[1, 2], help="Part of the challenge")
    parser.add_argument("--name", type=str, help="Name of the problem")

    parser.add_argument("--populate", action="store_true", help="Populate all completion scores")
    parser.add_argument("--undo", action="store_true", help="Undo a star for the specified part")

    args = parser.parse_args()

    has_year_day = args.year is not None and args.day is not None

    update_star = args.part is not None
    update_name = args.name is not None

    if (args.year is None) != (args.day is None):
        parser.error("--year and --day must be provided together.")

    if (update_star or update_name) and not has_year_day:
        parser.error("--part and --name require --year and --day.")

    if args.undo and not update_star:
        parser.error("--undo requires --part.")

    if has_year_day and not (update_star or update_name):
        parser.error("--year and --day require --part or --name.")

    if not (args.populate or update_star or update_name):
        parser.error("No action specified.")

    try:
        if has_year_day:
            validate_input(args.year, args.day, args.part)

        if update_name:
            update_problem_name(args.year, args.day, args.name)

        if update_star:
            update_completion(
                args.year, args.day, args.part, undo=args.undo
            )

        if args.populate or update_star:
            populate_completion_score()

    except (ValueError, FileNotFoundError) as e:
        parser.error(str(e))


if __name__ == "__main__":
    main()