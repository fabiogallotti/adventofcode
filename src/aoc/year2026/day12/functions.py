from collections import deque
from heapq import heappop, heappush

PAIRS = (("B", "L"), ("B", "R"), ("B", "T"), ("L", "R"), ("L", "T"), ("R", "T"))


def preprocessing_data(data):
    recursive = {}
    mundane = {}
    room = None
    prefix = 'Room "'
    suffix = '":'

    for raw_line in data:
        line = raw_line.strip()
        if not line:
            continue

        if line.startswith(prefix) and line.endswith(suffix):
            room = line[len(prefix) : -len(suffix)]
            recursive[room] = []
            mundane[room] = []
            continue

        if room is None:
            raise ValueError(f"Grid row before room header: {line!r}")

        if all(char in "#." for char in line):
            mundane[room].append(line)
        else:
            recursive[room].append(line)

    return recursive, mundane


def port_cells(n):
    mid = n // 2
    return {"T": (0, mid), "B": (n - 1, mid), "L": (mid, 0), "R": (mid, n - 1)}


def bfs_distance(grid, start, end):
    n = len(grid)
    seen = {start: 0}
    queue = deque([start])

    while queue:
        r, c = queue.popleft()
        if (r, c) == end:
            return seen[(r, c)]
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] != "#" and (nr, nc) not in seen:
                seen[(nr, nc)] = seen[(r, c)] + 1
                queue.append((nr, nc))

    return None


def leaf_shortcuts(grid):
    cells = port_cells(len(grid))
    return {(a, b): bfs_distance(grid, cells[a], cells[b]) for a, b in PAIRS}


def seam_node(i, j, side):
    return {
        "T": (2 * i, 2 * j + 1),
        "B": (2 * i + 2, 2 * j + 1),
        "L": (2 * i + 1, 2 * j),
        "R": (2 * i + 1, 2 * j + 2),
    }[side]


def expand(layout, shortcuts):
    n = len(layout)
    edges = {}

    for i, row in enumerate(layout):
        for j, name in enumerate(row):
            for (a, b), distance in shortcuts[name].items():
                if distance is None:
                    continue
                u, v = seam_node(i, j, a), seam_node(i, j, b)
                edges.setdefault(u, {})
                edges.setdefault(v, {})
                for x, y in ((u, v), (v, u)):
                    if distance + 1 < edges[x].get(y, float("inf")):
                        edges[x][y] = distance + 1

    mid = n // 2
    ports = {
        "T": (0, 2 * mid + 1),
        "B": (2 * n, 2 * mid + 1),
        "L": (2 * mid + 1, 0),
        "R": (2 * mid + 1, 2 * n),
    }

    def dijkstra(start):
        dist = {start: 0}
        queue = [(0, start)]
        while queue:
            d, node = heappop(queue)
            if d > dist[node]:
                continue
            for neighbor, weight in edges.get(node, {}).items():
                if d + weight < dist.get(neighbor, float("inf")):
                    dist[neighbor] = d + weight
                    heappush(queue, (d + weight, neighbor))
        return dist

    reach = {side: dijkstra(port) for side, port in ports.items()}
    result = {}
    for a, b in PAIRS:
        d = reach[a].get(ports[b])
        result[(a, b)] = None if d is None else d - 1
    return result


def solve(recursive, mundane, expansions):
    shortcuts = {room: leaf_shortcuts(grid) for room, grid in mundane.items()}
    for _ in range(expansions + 1):
        shortcuts = {room: expand(recursive[room], shortcuts) for room in recursive}
    return shortcuts["T"][("L", "R")]


def part_1(data):
    recursive, mundane = preprocessing_data(data)
    return solve(recursive, mundane, expansions=8)


def part_2(data):
    return "There is no part 2!"
