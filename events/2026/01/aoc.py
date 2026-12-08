def count_occurrences(input_: list[str]) -> dict[str, int]:
    counts = {}

    for line in input_:
        if line not in counts:
            counts[line] = 0

        counts[line] += 1

    return counts

def part_one(input_: list[str]):
    counts = count_occurrences(input_)

    sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)

    return int(sorted_counts[0][0]) * int(sorted_counts[1][0]) * int(sorted_counts[2][0])

def part_two(input_: list[str]):
    counts = count_occurrences(input_)

    sorted_counts = sorted(counts.items(), key=lambda x: x[1])

    return int(sorted_counts[0][0]) * int(sorted_counts[1][0]) * int(sorted_counts[2][0])
