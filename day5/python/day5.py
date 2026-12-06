from collections import deque
from collections.abc import Callable
from itertools import product
from pathlib import Path

from utils.read_file import parse_input

HERE = Path(__file__).parent
MAX_PRESSES = 3


def part_2(text: str) -> int:
    buttons = [make_button(token) for token in text.split()]

    possible_values = {0}
    queue = deque([0])

    while queue:
        value = queue.popleft()

        for button in buttons:
            next_value = button(value)

            # The screen cannot display more than four digits.
            if not 0 <= next_value <= 9999:
                next_value = value

            if next_value not in possible_values:
                possible_values.add(next_value)
                queue.append(next_value)

    return sum(possible_values)


def make_button(button_text: str) -> Callable[[int], int]:
    inner = button_text.strip("[]")

    if inner == "oct":
        return lambda v: int(f"{v:o}")

    if inner == "bksp":
        return lambda v: int(str(v)[:-1] or "0")

    if inner.startswith("*"):
        a = int(inner[1:])
        return lambda v: v * a

    if inner.startswith("/"):
        a = int(inner[1:])
        return lambda v: v // a

    if "->" in inner:
        old, new = inner.split("->")
        return lambda v: int(str(v).replace(old, new))

    return lambda v: int(inner) if v == 0 else int(str(v) + inner)


def part_1(text: str) -> int:
    buttons = [make_button(token) for token in text.split()]
    possible_values = {0}

    for presses in range(1, MAX_PRESSES + 1):
        for sequence in product(buttons, repeat=presses):
            value = 0
            for press in sequence:
                value = press(value)
            possible_values.add(value)

    return sum(possible_values)


def main():
    text = parse_input(HERE / "input.txt", False)
    print(f"Part 1: {part_1(text)}")
    print(f"Part 2: {part_2(text)}")


if __name__ == "__main__":
    main()
