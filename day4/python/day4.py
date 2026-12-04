from pathlib import Path

from utils.read_file import parse_input

HERE = Path(__file__).parent


def count_fewest_instructions(barcode: str) -> int:
    n = len(barcode)

    for k in range(1, n + 1):
        pattern: list[str | None] = [None] * k
        valid = True

        for i, colour in enumerate(barcode):
            if colour == "?":
                continue

            position = i % k

            if pattern[position] is None:
                pattern[position] = colour
            elif pattern[position] != colour:
                valid = False
                break

        if valid:
            return k

    return n


def part_1():
    data = parse_input(HERE / "input.txt")
    total = 0
    for barcode in data:
        total += count_fewest_instructions(barcode)

    return total


def part_2():
    stripped = "".join(parse_input(HERE / "input.txt", False).split())
    return count_fewest_instructions(stripped)


def main():
    print(f"Part 1: {part_1()}")
    print(f"Part 2: {part_2()}")


if __name__ == "__main__":
    main()
