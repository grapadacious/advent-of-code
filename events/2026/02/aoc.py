PATTERN = ["r", "o", "y", "g", "b", "v"]

def part_one(input_: list[str]):
    pos = 0
    total = 0
    for c in input_:
        d = 0
        while PATTERN[pos] != c:
            d += 1
            pos = (pos + 1) % len(PATTERN)

        if d == 0:
            d = 6

        total += d

    return total

def part_two(input_: list[str]):
    weights = { "r": 0, "v": 1, "b": 2, "g": 3, "y": 4, "o": 5 }

    sorted_input = sorted(input_, key=lambda x: weights[x])

    return part_one(sorted_input)
