def is_single_instruction(line: str) -> bool:
    pc = None
    for c in line:
        if c == "?":
            continue

        if pc is not None and c != pc:
            return False

        pc = c

    return True

def part_one(input_: list[str]):
    total = 0

    for line in input_:
        if is_single_instruction(line):
            total += 1
            continue

    return total

def part_two(input_: list[str]):
    pass
