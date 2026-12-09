import itertools

from pydantic import BaseModel

DIRS = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
OPP = {"U": "D", "D": "U", "L": "R", "R": "L"}
SHAPE = {"|": "UD", "-": "LR", "F": "DR", "7": "DL", "L": "UR", "J": "UL"}
BY = {frozenset(v): k for k, v in SHAPE.items()}
COST = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

Cell = tuple[int, int]


class Board(BaseModel):
    n: int
    loops: bool
    avail: dict[Cell, set[str]]
    chosen: dict[Cell, set[str]]
    other: dict[Cell, Cell]
    size: dict[Cell, int]
    queue: list[Cell] = []

    @classmethod
    def from_grid(cls, grid, loops):
        H, W = len(grid), len(grid[0])
        avail = {
            (r, c): {
                d
                for d, (dr, dc) in DIRS.items()
                if 0 <= r + dr < H and 0 <= c + dc < W and grid[r + dr][c + dc] != "#"
            }
            for r, c in itertools.product(range(H), range(W))
            if grid[r][c] != "#"
        }
        board = cls(
            n=len(avail),
            loops=loops,
            avail=avail,
            chosen={x: set() for x in avail},
            other={x: x for x in avail},
            size=dict.fromkeys(avail, 1),
        )
        for (r, c), dirs in list(board.avail.items()):
            t = grid[r][c]
            if t in SHAPE:
                for d in list(dirs):
                    if d in SHAPE[t]:
                        board.choose((r, c), d)
                    else:
                        board.exclude((r, c), d)
        board.queue += list(board.avail)
        return board

    def step(self, x, d):
        return (x[0] + DIRS[d][0], x[1] + DIRS[d][1])

    def exclude(self, x, d):
        y = self.step(x, d)
        self.avail[x].discard(d)
        self.avail[y].discard(OPP[d])
        self.queue += [x, y]

    def choose(self, x, d):
        if d in self.chosen[x]:
            return
        y = self.step(x, d)
        self.chosen[x].add(d)
        self.chosen[y].add(OPP[d])
        self.queue += [x, y]
        if not self.loops:
            return
        ex, ey = self.other[x], self.other[y]
        if ex == y:
            return
        total = self.size[ex] + self.size[ey]
        self.other[ex], self.other[ey] = ey, ex
        self.size[ex] = self.size[ey] = total
        if total < self.n:
            for dd in list(self.avail[ex]):
                if self.step(ex, dd) == ey and dd not in self.chosen[ex]:
                    self.exclude(ex, dd)

    def propagate(self):
        while self.queue:
            x = self.queue.pop()
            a, ch = self.avail[x], self.chosen[x]
            for d in list(a - ch):
                if len(ch) == 2:
                    self.exclude(x, d)
                elif len(a) == 2:
                    self.choose(x, d)

    def score(self):
        return sum(
            COST[BY[frozenset(ch)]] * (1 + r + 1000 * c)
            for (r, c), ch in self.chosen.items()
            if len(ch) == 2
        )


def solve(data, loops):
    board = Board.from_grid([list(line) for line in data], loops)
    board.propagate()
    return board.score()


def part_1(data):
    return solve(data, loops=False)


def part_2(data):
    return solve(data, loops=True)
