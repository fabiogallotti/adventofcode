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

EXERCISES = """\
from aoc.functions.read_input import read_input
from aoc.inputs.path import PATH

from .functions import part_1, part_2

data = read_input(f"{PATH}/__YEAR__/day__DAY__.txt")

print(f"First part: {part_1(data)}")

print(f"Second part: {part_2(data)}")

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
    year_dir = PACKAGE_ROOT / f"year{year}"
    day_dir = year_dir / f"day{day_name}"
    input_file = INPUTS_ROOT / str(year) / f"day{day_name}.txt"
    test_dir = TESTS_ROOT / f"{year}"
    test_file = test_dir / f"test_{year}day{day_name}.py"

    if day_dir.exists():
        typer.echo(f"{day_dir} already exists.", err=True)
        raise typer.Exit(code=1)

    day_dir.mkdir(parents=True)
    (day_dir / "functions.py").write_text(FUNCTIONS)
    (day_dir / "exercises.py").write_text(fill(EXERCISES, year, day_name))

    test_dir.mkdir(parents=True, exist_ok=True)
    test_file.write_text(fill(TEST, year, day_name))

    input_file.parent.mkdir(parents=True, exist_ok=True)
    input_file.touch(exist_ok=True)

    root = PACKAGE_ROOT.parent.parent
    typer.echo(f"Created {day_dir.relative_to(root)}")
    typer.echo(f"Created {test_file.relative_to(root)}")
    typer.echo(f"Paste your puzzle input into {input_file.relative_to(root)}")
