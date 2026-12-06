from pathlib import Path

from utils.read_file import parse_input

HERE = Path(__file__).parent


def count_fewest_instructions(barcode: str) -> int:
    """Find the smallest period that all barcode rows can satisfy."""
    length = len(barcode)
    for period in range(1, length + 1):
        if all(
            len({value for value in barcode[offset::period] if value != "?"}) <= 1
            for offset in range(period)
        ):
            return period
    return length


def part_1():
    data = parse_input(HERE / "input.txt")
    total = 0
    for barcode in data:
        total += count_fewest_instructions(barcode)

    return total


def part_2():
    stripped = "".join(parse_input(HERE / "input.txt", False).strip())
    return count_fewest_instructions(stripped)


def main():
    print(f"Part 1: {part_1()}")
    print(f"Part 2: {part_2()}")


if __name__ == "__main__":
    main()
