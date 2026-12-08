from typer import Typer

from aoc.cli.new import new
from aoc.cli.readme_cli import readme
from aoc.cli.run import run

app = Typer(no_args_is_help=True, add_completion=False)
app.command("run")(run)
app.command("new")(new)
app.command("readme")(readme)
