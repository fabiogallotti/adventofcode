import heapq
from collections import deque
from functools import cache
from math import prod

DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def preprocessing_data(data):
    lines = data.splitlines() if isinstance(data, str) else list(data)
    regions, current = [], []
    for line in lines:
        if line := line.strip():
            current.append(line)
        elif current:
            regions.append(current)
            current = []
    if current:
        regions.append(current)
    return regions


def find(grid, char):
    return [(r, c) for r, line in enumerate(grid) for c, ch in enumerate(line) if ch == char]


def distances_from(grid, start):
    dist = {start: 0}
    queue = deque([start])
    while queue:
        r, c = queue.popleft()
        for d_r, d_c in DIRECTIONS:
            nr, nc = r + d_r, c + d_c
            if (
                0 <= nr < len(grid)
                and 0 <= nc < len(grid[nr])
                and grid[nr][nc] != "#"
                and (nr, nc) not in dist
            ):
                dist[(nr, nc)] = dist[(r, c)] + 1
                queue.append((nr, nc))
    return dist


def region_cost(grid):
    shelters = find(grid, "S")
    costs = []
    for robot in find(grid, "@"):
        dist = distances_from(grid, robot)
        costs.append([dist.get(s, 10**6) for s in shelters])
    return min_assignment(costs)


def min_assignment(costs):
    robots, shelters = len(costs), len(costs[0])

    @cache
    def best(robot, taken):
        if robot == robots:
            return 0
        return min(
            costs[robot][s] + best(robot + 1, taken | (1 << s))
            for s in range(shelters)
            if not taken & (1 << s)
        )

    return best(0, 0)


def part_1(data):
    return prod(region_cost(grid) for grid in preprocessing_data(data))


def nearest_shelter_distance(grid):
    best = {}
    for shelter in find(grid, "S"):
        for pos, d in distances_from(grid, shelter).items():
            if d < best.get(pos, float("inf")):
                best[pos] = d
    return best


def broadcast(grid, robots, move):
    d_r, d_c = move
    targets = {}
    for r, c in robots:
        nr, nc = r + d_r, c + d_c
        targets[(r, c)] = (r, c) if grid[nr][nc] == "#" else (nr, nc)

    changed = True
    while changed:
        changed = False
        staying = {p for p, t in targets.items() if t == p}
        for p, t in targets.items():
            if t != p and t in staying:
                targets[p] = p
                changed = True
    return tuple(sorted(targets.values()))


def region_cost_2(grid):
    shelters = set(find(grid, "S"))
    h = nearest_shelter_distance(grid)
    start = tuple(sorted(find(grid, "@")))

    def heuristic(robots):
        return max(h.get(p, float("inf")) for p in robots)

    best = {start: 0}
    heap = [(heuristic(start), 0, start)]
    while heap:
        _, steps, robots = heapq.heappop(heap)
        if steps > best[robots]:
            continue
        if all(p in shelters for p in robots):
            return steps
        for move in DIRECTIONS:
            nxt = broadcast(grid, robots, move)
            if steps + 1 < best.get(nxt, float("inf")):
                best[nxt] = steps + 1
                heapq.heappush(heap, (steps + 1 + heuristic(nxt), steps + 1, nxt))
    return None


def part_2(data):
    return prod(region_cost_2(grid) for grid in preprocessing_data(data))
