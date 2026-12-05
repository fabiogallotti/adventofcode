from enum import Enum


def preprocess_input(data):
    return list(data[0])


class Waypoint(Enum):
    r = 0
    o = 1
    y = 2
    g = 3
    b = 4
    v = 5


def part_1(data):
    data = preprocess_input(data)
    total_waypoints = len(Waypoint)

    total = 0
    value = Waypoint.r.value
    for i in range(len(data)):
        next_value = Waypoint[data[i]].value

        total += (next_value - value) % total_waypoints or total_waypoints

        value = Waypoint[data[i]].value

    return total


def part_2(data):
    data = preprocess_input(data)

    waypoints_dict = {}

    for elem in data:
        if elem in waypoints_dict:
            waypoints_dict[elem] += 1
        else:
            waypoints_dict[elem] = 1

    waypoints_dict = dict(
        sorted(waypoints_dict.items(), key=lambda x: Waypoint[x[0]].value, reverse=True)
    )

    total = 0
    previous = Waypoint.r

    for name, count in waypoints_dict.items():
        current = Waypoint[name]
        total += compute_total_current(current, previous, count)
        previous = current

    return total


def compute_total_current(current: Waypoint, previous: Waypoint, current_count: int) -> int:
    total_waypoints = len(Waypoint)
    previous_value = total_waypoints if current.name == Waypoint.r.name else previous.value

    return current.value - previous_value + total_waypoints * current_count
