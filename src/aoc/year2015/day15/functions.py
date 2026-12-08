def preprocessing_data(data):
    ingredients = {}
    for line in data:
        parts = line.replace(",", "").replace(":", "").split()
        name = parts[0]
        capacity, durability, flavor, texture, calories = (int(parts[i]) for i in range(2, 11, 2))
        ingredients[name] = (capacity, durability, flavor, texture, calories)
    return ingredients


def part_1(data):
    return best_score(data)


def compositions(n, k):
    if k == 1:
        yield (n,)
        return
    for i in range(n + 1):
        for rest in compositions(n - i, k - 1):
            yield (i, *rest)


def best_score(data, calorie_target=None):
    ingredients = preprocessing_data(data)
    props = list(ingredients.values())
    best = 0
    for amounts in compositions(100, len(props)):
        totals = [sum(amounts[k] * p[i] for k, p in enumerate(props)) for i in range(5)]
        if calorie_target is not None and totals[4] != calorie_target:
            continue
        score = 1
        for t in totals[:4]:
            score *= max(t, 0)
        best = max(best, score)
    return best


def part_2(data):
    return best_score(data, calorie_target=500)
