from pathlib import Path

import typer

README = Path("README.md")
SRC = Path("src/aoc")
START, END = "<!-- aoc-table:start -->", "<!-- aoc-table:end -->"


def readme(
    check: bool = typer.Option(False, "--check", help="Fail if README is outdated."),
) -> None:
    """Regenerate the progress table in README.md."""
    text = README.read_text()
    if START not in text or END not in text:
        raise typer.BadParameter(f"README.md must contain {START} and {END}")
    head, rest = text.split(START, 1)
    _, tail = rest.split(END, 1)
    new = f"{head}{START}\n{build_table()}\n{END}{tail}"
    if check:
        raise typer.Exit(code=0 if new == text else 1)
    README.write_text(new)
    typer.echo("README.md updated")


def build_table() -> str:
    years = sorted(p.name[4:] for p in SRC.glob("year[0-9]*"))
    solved = {y: {int(d.name[3:]) for d in (SRC / f"year{y}").glob("day[0-9]*")} for y in years}
    lines = [
        "|    | " + " | ".join(years) + " |",
        "| -- |" + " --- |" * len(years),
    ]
    for day in range(1, 26):
        cells = [
            f"[✓]({(SRC / f'year{y}' / f'day{day:02d}').as_posix()})" if day in solved[y] else ""
            for y in years
        ]
        lines.append(f"| {day:02d} | " + " | ".join(cells) + " |")
    return "\n".join(lines)
