from typing import NamedTuple

EPS = 1e-9


class Loc(NamedTuple):
    x: int
    y: int


def preprocessing_data(data):
    instructions = {}
    for elem in data:
        parts = elem.split(" ")
        if "between" in parts[2:]:
            rule = [parts[3], parts[5]]
        elif "from" in parts[2:]:
            x, y = map(int, parts[2].split(","))
            rule = [Loc(x=x, y=y), parts[4]]
        else:
            x, y = map(int, parts[3].split(","))
            rule = [Loc(x=x, y=y)]
        key = parts[0]
        while key in instructions:
            key += "#"
        instructions[key] = rule
    return instructions


def part_1(data):
    instructions = preprocessing_data(data)
    res = solve_matrix(instructions, "SHOVEL")
    return f"{res.x:g},{res.y:g}"


def part_2(data):
    instructions = preprocessing_data(data)
    res = solve_matrix(instructions, "X")
    return f"{res.x:g},{res.y:g}"


def solve_matrix(instructions, target):
    names = {}
    for key, ins in instructions.items():
        for n in [key.rstrip("#")] + [r for r in ins if isinstance(r, str)]:
            names.setdefault(n, len(names))
    n = len(names)

    M = []
    for key, ins in instructions.items():
        name = key.rstrip("#")
        r = [0.0] * (n + 2)
        if len(ins) == 1:
            r[names[name]] += 1
            r[n], r[n + 1] = float(ins[0].x), float(ins[0].y)
        elif isinstance(ins[0], Loc):
            r[names[name]] += 1
            r[names[ins[1]]] -= 1
            r[n], r[n + 1] = float(ins[0].x), float(ins[0].y)
        else:
            r[names[name]] += 2
            r[names[ins[0]]] -= 1
            r[names[ins[1]]] -= 1
        M.append(r)

    pivots, row = {}, 0
    for col in range(n):
        sel = max(range(row, len(M)), key=lambda i: abs(M[i][col]), default=None)
        if sel is None or abs(M[sel][col]) < EPS:
            continue
        M[row], M[sel] = M[sel], M[row]
        pv = M[row][col]
        M[row] = [v / pv for v in M[row]]
        for i in range(len(M)):
            if i != row and abs(M[i][col]) > EPS:
                f = M[i][col]
                M[i] = [a - f * b for a, b in zip(M[i], M[row], strict=False)]
        pivots[col] = row
        row += 1

    t = names[target]
    if t not in pivots:
        raise ValueError(f"{target} not determined")
    r = M[pivots[t]]
    if free := [c for c in range(n) if c != t and abs(r[c]) > EPS]:
        inv = {v: k for k, v in names.items()}
        raise ValueError(f"{target} still depends on: {[inv[c] for c in free]}")
    return Loc(x=r[n], y=r[n + 1])
