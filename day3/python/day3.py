from itertools import combinations
from pathlib import Path

from utils.read_file import parse_input, parse_lines_to_map
from utils.search import find_all

HERE = Path(__file__).parent


def part_1_count_thy_blessed_trees(map: list[list[str]]):
    trees = find_all(map, "#")
    if len(trees) < 4:
        return 0

    pts = set(trees)
    count = 0
    for row, col in pts:
        for row2, col2 in pts:
            # e.g (row, col) is the top-left corner; (row2, col2) is the top-right corner
            if row2 == row and col2 > col:
                size = col2 - col
                if (row + size, col) in pts and (row + size, col2) in pts:
                    count += 1

    print(f"Part1: Found {count} squares:")


def part_2_spinning_around_the_christmas_tree(map: list[list[str]]):
    trees = find_all(map, "#")
    if len(trees) < 4:
        return 0

    pts = set(trees)
    found = set()
    for (row1, col1), (row2, col2) in combinations(pts, 2):
        dr, dc = row2 - row1, col2 - col1

        # Rotate the edge vector 90 degrees to get the other two corners
        p3 = (row2 - dc, col2 + dr)
        p4 = (row1 - dc, col1 + dr)
        if p3 in pts and p4 in pts:
            found.add(frozenset([(row1, col1), (row2, col2), p3, p4]))
    squares = [tuple(sorted(s)) for s in found]

    print(f"Part2: Found {len(squares)} squares")


def main() -> None:
    data = parse_input(HERE / "input.txt")
    map = parse_lines_to_map(data)
    part_1_count_thy_blessed_trees(map)
    part_2_spinning_around_the_christmas_tree(map)


if __name__ == "__main__":
    main()
