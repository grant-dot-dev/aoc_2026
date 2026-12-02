from collections import Counter
from math import prod
from pathlib import Path

from utils.read_file import parse_input

HERE = Path(__file__).parent


def product_of_keys(items) -> int:
    return prod(int(key) for key, _ in items)


def part1_2() -> tuple[int, int]:
    data = [line.strip() for line in parse_input(HERE / "input.txt") if line.strip()]
    ranked = Counter(data).most_common()
    return product_of_keys(ranked[-3:]), product_of_keys(ranked[:3])


def main():
    part1, part2 = part1_2()
    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")


if __name__ == "__main__":
    main()
