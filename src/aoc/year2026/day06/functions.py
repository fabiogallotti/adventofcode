import networkx as nx


def create_graph(data):
    graph = nx.Graph()
    for elem in data:
        light, connected_to = elem.split("-")
        for l in connected_to.split(","):
            graph.add_edge(light, l)
    return graph


def part_1(data):
    graph = create_graph(data)
    return int(nx.center(graph)[0])


def part_2(data, coordinates, to_find):
    graph = create_graph(data)

    corners = [n for n in graph if graph.degree(n) == 2]
    start = corners[0]
    d0 = nx.single_source_shortest_path_length(graph, start)
    side = max(d0.values()) // 2

    c1, c2 = [c for c in corners if d0[c] == side]
    d1 = nx.single_source_shortest_path_length(graph, c1)
    d2 = nx.single_source_shortest_path_length(graph, c2)

    local = {n: ((d0[n] - d1[n] + side) // 2, (d0[n] - d2[n] + side) // 2) for n in graph}

    for swap in (False, True):
        for fx in (1, -1):
            for fy in (1, -1):
                x1, y1 = place(local, "1", swap, fx, fy, 0, 0)
                dx, dy = coordinates["1"][0] - x1, coordinates["1"][1] - y1

                if all(place(local, n, swap, fx, fy, dx, dy) == p for n, p in coordinates.items()):
                    x, y = place(local, to_find, swap, fx, fy, dx, dy)
                    return f"{x},{y}"


def place(local, n, swap, fx, fy, dx, dy):
    x, y = local[n]
    if swap:
        x, y = y, x
    return x * fx + dx, y * fy + dy
