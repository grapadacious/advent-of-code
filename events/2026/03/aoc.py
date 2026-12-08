def get_points(input_: list[str]):
    s = set()

    for y in range(len(input_)):
        for x in range(len(input_[y])):
            if input_[y][x] == '#':
                s.add((x, y))

    return s

def get_max_width(input_: list[str]):
    h = len(input_) - 1
    w = len(input_[0]) - 1

    return max(h, w)

def has_square(points: set[tuple[int, int]], top_left: tuple[int, int], width: int) -> bool:
    if (top_left[0], top_left[1] + width) not in points:
        return False
    if (top_left[0] + width, top_left[1]) not in points:
        return False
    if (top_left[0] + width, top_left[1] + width) not in points:
        return False
    return True

def part_one(input_: list[str]):
    points = get_points(input_)
    max_width = get_max_width(input_)
    total = 0

    for point in points:
        for i in range(1, max_width + 1):
            if has_square(points, point, i):
                total += 1

    return total


def part_two(input_: list[str]):
    pass
