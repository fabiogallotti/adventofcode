def preprocessing_data(data):
    reindeer = {}
    for line in data:
        parts = line.split()
        name, speed, run, rest = parts[0], int(parts[3]), int(parts[6]), int(parts[-2])
        reindeer[name] = {"speed": speed, "run": run, "rest": rest}

    return reindeer


def part_1(data, t=2503):
    reindeer = preprocessing_data(data)
    return max(distance(r, t) for r in reindeer.values())


def distance(r, t):
    cycle = r["run"] + r["rest"]
    full = t // cycle
    left = t % cycle
    return (full * r["run"] + min(left, r["run"])) * r["speed"]


def part_2(data, t=2503):
    reindeer = preprocessing_data(data)
    points = dict.fromkeys(reindeer, 0)
    for sec in range(1, t + 1):
        dists = {n: distance(r, sec) for n, r in reindeer.items()}
        lead = max(dists.values())
        for n, d in dists.items():
            if d == lead:
                points[n] += 1
    return max(points.values())
