from pathlib import Path
from typing import Annotated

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


def new(
    year: Annotated[int, typer.Argument(help="Puzzle year, e.g. 2026.")],
    day: Annotated[int, typer.Argument(min=1, max=25, help="Puzzle day.")],
) -> None:
    """Create the default files for a new Advent of Code day."""
    day_name = f"{day:02d}"
    year_name = f"year{year}"

    year_dir = PACKAGE_ROOT / year_name
    day_dir = year_dir / f"day{day_name}"

    day_file = day_dir / "functions.py"
    input_file = INPUTS_ROOT / year_name / f"day{day_name}.txt"
    test_dir = TESTS_ROOT / year_name
    test_file = test_dir / f"test_day{day_name}.py"

    if day_dir.exists():
        typer.echo(f"{day_dir} already exists.", err=True)
        raise typer.Exit(code=1)

    day_dir.mkdir(parents=True)
    day_file.write_text(FUNCTIONS)

    test_dir.mkdir(parents=True, exist_ok=True)
    test_file.write_text(fill(TEST, year, day_name))

    input_file.parent.mkdir(parents=True, exist_ok=True)
    input_file.touch(exist_ok=True)

    root = PACKAGE_ROOT.parent.parent
    typer.echo(f"Created {day_file.relative_to(root)}")
    typer.echo(f"Created {test_file.relative_to(root)}")
    typer.echo(f"Paste your puzzle input into {input_file.relative_to(root)}")
