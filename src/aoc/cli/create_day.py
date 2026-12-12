from pathlib import Path

import typer

PACKAGE_ROOT = Path(__file__).parent.parent
INPUTS_ROOT = PACKAGE_ROOT / "inputs"
TESTS_ROOT = PACKAGE_ROOT.parent.parent / "tests"

FUNCTIONS = """\
def part_1(data):
    return 0


def part_2(data):
    return 0
"""

TEST = """\
from aoc.year__YEAR__.day__DAY__.functions import part_1, part_2

EXAMPLE_1 = [""]


def test_part_1():
    assert part_1(EXAMPLE_1) == 0


def test_part_2():
    assert part_2(EXAMPLE_1) == 0
"""


def fill(template: str, year: int, day_name: str) -> str:
    return template.replace("__YEAR__", str(year)).replace("__DAY__", day_name)


def create_day(year: int, day: int) -> Path | None:
    """Create the files for a day. Return the input file path, or None if the day already exists."""
    day_name = f"{day:02d}"
    year_name = f"year{year}"

    day_dir = PACKAGE_ROOT / year_name / f"day{day_name}"
    day_file = day_dir / "functions.py"
    input_file = INPUTS_ROOT / year_name / f"day{day_name}.txt"
    test_dir = TESTS_ROOT / year_name
    test_file = test_dir / f"test_day{day_name}.py"

    if day_dir.exists():
        return None

    day_dir.mkdir(parents=True)
    day_file.write_text(FUNCTIONS)

    test_dir.mkdir(parents=True, exist_ok=True)
    test_file.write_text(fill(TEST, year, day_name))

    input_file.parent.mkdir(parents=True, exist_ok=True)
    input_file.touch(exist_ok=True)

    root = PACKAGE_ROOT.parent.parent
    typer.echo(f"Created {day_file.relative_to(root)}")
    typer.echo(f"Created {test_file.relative_to(root)}")
    return input_file
