from typer import Typer

from aoc.cli.new import create
from aoc.cli.readme import readme
from aoc.cli.run import run

app = Typer(no_args_is_help=True, add_completion=False)
app.command("run")(run)
app.command("new")(create)
app.command("readme")(readme)
