from collections import Counter
from pathlib import Path

from utils.read_file import parse_input

HERE = Path(__file__).parent
PATTERN = "roygbv"
INDEX = {color: i for i, color in enumerate(PATTERN)}


def steps_to(pos: int, color: str) -> int:
    """Steps clockwise from pos to color (one full lap for a full turn)."""
    return (INDEX[color] - pos) % len(PATTERN) or len(PATTERN)


def traverse_the_rainbow(program: str, pos: int = 0) -> int:
    """Part 1: follow the instruction sequence in its original order."""
    total = 0
    for color in program:
        if color in INDEX:
            total += steps_to(pos, color)
            pos = INDEX[color]
    return total


def hop_over_the_rainbow(program: str, pos: int = 0) -> int:
    """Part 2: repeatedly visit the remaining color furthest clockwise."""
    counts = Counter(c for c in program if c in INDEX)
    total = 0

    while counts:
        best = max(counts, key=lambda c: steps_to(pos, c))
        total += steps_to(pos, best)
        pos = INDEX[best]

        counts[best] -= 1
        if counts[best] == 0:
            del counts[best]

    return total


def main() -> None:
    program = parse_input(HERE / "input.txt", False).strip()
    print(f"Part 1: {traverse_the_rainbow(program)}")
    print(f"Part 2: {hop_over_the_rainbow(program)}")


if __name__ == "__main__":
    main()
