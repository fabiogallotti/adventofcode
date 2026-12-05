def preprocessing_data(data):
    data = data[0].split(" ")

    return {elem.strip("[]") for elem in data}


def press(value, button):
    string_value = str(value)
    if button == "oct":
        return int(oct(value)[2:])
    if button == "bksp":
        return int(string_value[:-1] or 0)
    if button.startswith("*"):
        return value * int(button[1:])
    if button.startswith("/"):
        return value // int(button[1:])
    if "->" in button:
        a, c = button.split("->")
        return int(string_value.replace(a, c))
    return int(string_value + button) if value else int(button)


def part_1(data):
    buttons = preprocessing_data(data)
    seen, current = {0}, {0}
    for _ in range(3):
        current = {press(value, button) for value in current for button in buttons}
        seen |= current
    return sum(seen)


def part_2(data):
    buttons = preprocessing_data(data)
    seen, current = {0}, {0}
    while True:
        current = {
            press(value, button)
            for value in current
            for button in buttons
            if len(str(press(value, button))) < 5
        }
        if seen == current:
            break
        else:
            seen |= current

    return sum(seen)
