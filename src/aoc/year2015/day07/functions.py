def preprocessing(data):
    circuit = {}
    for line in data:
        expression, wire = line.split(" -> ")
        circuit[wire] = expression.split()
    return circuit


def part_1(data):
    circuit = preprocessing(data)
    return get_value(circuit, {}, "a")


def get_value(circuit, known, name):
    if name.isdigit():
        return int(name)

    if name in known:
        return known[name]

    tokens = circuit[name]

    if len(tokens) == 1:
        result = get_value(circuit, known, tokens[0])
    elif tokens[0] == "NOT":
        result = ~get_value(circuit, known, tokens[1]) & 65535
    else:
        left = get_value(circuit, known, tokens[0])
        right = get_value(circuit, known, tokens[2])
        if tokens[1] == "AND":
            result = left & right
        elif tokens[1] == "OR":
            result = left | right
        elif tokens[1] == "LSHIFT":
            result = (left << right) & 65535
        else:
            result = left >> right

    known[name] = result
    return result


def part_2(data):
    circuit = preprocessing(data)
    a = get_value(circuit, {}, "a")
    circuit["b"] = [str(a)]
    return get_value(circuit, {}, "a")
