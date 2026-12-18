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
    
    if part not in (1, 2):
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
            year_lines[i] = " | ".join(columns).strip()
            break
        else:
            raise ValueError(f"Day {day} not found in README for year {year}.")

    year_content = "\n".join(year_lines).strip() + "\n"
    year_readme.write_text(year_content, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Update README.md with new star counts.")
    
    parser.add_argument("--year", type=int, help="Year of the challenge")
    parser.add_argument("--day", type=int, help="Day of the challenge")
    parser.add_argument("--part", type=int, choices=[1, 2], help="Part of the challenge")

    parser.add_argument("--populate", action="store_true", help="Populate all completion scores")
    parser.add_argument("--undo", action="store_true", help="Undo a star for the specified part")
    
    args = parser.parse_args()

    has_any = any(arg is not None for arg in (args.year, args.day, args.part))

    has_all = all(arg is not None for arg in (args.year, args.day, args.part))

    if has_any and not has_all:
        parser.error("--year, --day, and --part must be provided together.")

    if args.undo and not has_all:
        parser.error("--undo requires --year, --day, and --part.")

    if not args.populate and not has_all:
        parser.error("No action specified.")

    try:
        if has_all:
            validate_input(args.year, args.day, args.part)
            update_completion(args.year, args.day, args.part, undo=args.undo)

        if args.populate or has_all:
            populate_completion_score()

    except (ValueError, FileNotFoundError) as e:
        parser.error(str(e))

if __name__ == "__main__":
    main()