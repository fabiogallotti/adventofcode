import runpy
from importlib.util import find_spec
from typing import Annotated

from typer import Argument, Exit, echo


def run(
    year: Annotated[int, Argument(help="Puzzle year, e.g. 2026.")],
    day: Annotated[int, Argument(min=1, max=25, help="Puzzle day.")],
) -> None:
    """Run an Advent of Code solution."""
    module = f"aoc.year{year}.day{day:02d}.exercises"

    try:
        spec = find_spec(module)
    except ModuleNotFoundError as exc:
        if exc.name is None or not (module == exc.name or module.startswith(f"{exc.name}.")):
            raise
        spec = None

    if spec is None:
        echo(f"No solution found for {year}, day {day:02d}.", err=True)
        raise Exit(code=1)

    runpy.run_module(module, run_name="__main__", alter_sys=True)
