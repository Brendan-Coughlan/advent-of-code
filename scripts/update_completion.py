import argparse
import re
from pathlib import Path
from datetime import date


ROOT_DIR = Path(__file__).resolve().parents[1]
ROOT_README = ROOT_DIR / "README.md"


def populate_all_completion_scores() -> None:
    for year in range(2015, date.today().year + 1):
        YEAR_README = ROOT_DIR / str(year) / "README.md"

        if not YEAR_README.is_file():
            continue

        content = YEAR_README.read_text(encoding="utf-8")
        lines = content.splitlines()

        completed_count = content.count("| ⭐ |")

        for i in range(len(lines)):
            if "Progress: " in lines[i]:
                lines[i] = re.sub(r"\d+(?=/)", str(completed_count), lines[i], count=1)

        content = "\n".join(lines).strip()
        YEAR_README.write_text(content, encoding="utf-8")

        replace_completion_score(year, completed_count)

def replace_completion_score(year: int, new_number: int) -> None:
    content = ROOT_README.read_text(encoding="utf-8")

    lines = content.splitlines()

    for i in range(len(lines)):
        if lines[i].startswith(f"| {str(year)} |"):
            lines[i] = re.sub(r"\d+(?=/)", str(new_number), lines[i], count=1)

    content = "\n".join(lines)

    ROOT_README.write_text(content, encoding="utf-8")


def update_completion(year: int, day: int, part: int):
    YEAR_README = ROOT_DIR / str(year) / "README.md"

    if not YEAR_README.is_file():
        raise FileNotFoundError(f"README for year {year} not found.")

    content = YEAR_README.read_text(encoding="utf-8")

    lines = content.splitlines()

    for i in range(len(lines)):
        if lines[i].startswith(f"| {day:02d} |"):
            columns = lines[i].replace(" ", "").split("|")
            if part == 1:
                columns[3] = "⭐"
            elif part == 2:
                columns[4] = "⭐"
            lines[i] = " | ".join(columns).strip()

    content = "\n".join(lines)
    YEAR_README.write_text(content, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Update README_TEST.md with new star counts.")
    
    parser.add_argument("--year", type=int, help="Year of the challenge")
    parser.add_argument("--day", type=int, help="Day of the challenge")
    parser.add_argument("--part", type=int, choices=[1, 2], help="Part of the challenge")

    parser.add_argument("--populate", action="store_true", help="Populate all completion scores")
    
    args = parser.parse_args()

    if args.populate:
        populate_all_completion_scores()

    if args.year and args.day and args.part:
        update_completion(args.year, args.day, args.part)
        populate_all_completion_scores()


if __name__ == "__main__":
    main()