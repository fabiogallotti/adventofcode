from importlib import import_module
from importlib.util import find_spec
from typing import Annotated

from typer import Argument, Exit, echo

from aoc.functions.read_input import read_input
from aoc.inputs.path import PATH


def run(
    year: Annotated[int, Argument(help="Puzzle year, e.g. 2026.")],
    day: Annotated[int, Argument(min=1, max=25, help="Puzzle day.")],
) -> None:
    """Run an Advent of Code solution."""
    module_name = f"aoc.year{year}.day{day:02d}.functions"

    try:
        spec = find_spec(module_name)
    except ModuleNotFoundError:
        spec = None

    if spec is None:
        echo(f"No solution found for {year}, day {day:02d}.", err=True)
        raise Exit(code=1)

    module = import_module(module_name)
    data = read_input(f"{PATH}/year{year}/day{day:02d}.txt")

    echo(f"First part: {module.part_1(data)}")
    echo(f"Second part: {module.part_2(data)}")
