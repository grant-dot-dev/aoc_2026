from itertools import combinations
from pathlib import Path

from utils.read_file import parse_input, parse_lines_to_map
from utils.search import find_all

HERE = Path(__file__).parent


def part_1_count_thy_blessed_trees(grid: list[list[str]]) -> int:
    """Count axis-aligned squares whose top edge is horizontal."""
    trees = find_all(grid, "#")
    if len(trees) < 4:
        return 0

    points = set(trees)
    count = 0
    for (row, col), (top_row, top_col) in combinations(points, 2):
        if top_row != row or top_col <= col:
            continue

        side = top_col - col
        if (row + side, col) in points and (row + side, top_col) in points:
            count += 1

    return count


def part_2_spinning_around_the_christmas_tree(grid: list[list[str]]) -> int:
    """Count unique squares of any orientation."""
    trees = find_all(grid, "#")
    if len(trees) < 4:
        return 0

    points = set(trees)
    found: set[frozenset[tuple[int, int]]] = set()
    for (row1, col1), (row2, col2) in combinations(points, 2):
        dr, dc = row2 - row1, col2 - col1

        # Rotate the edge vector 90 degrees clockwise.
        p3 = (row2 - dc, col2 + dr)
        p4 = (row1 - dc, col1 + dr)
        if p3 in points and p4 in points:
            found.add(
                frozenset(((row1, col1), (row2, col2), p3, p4))
            )

    return len(found)


def main() -> None:
    data = parse_input(HERE / "input.txt")
    grid = parse_lines_to_map(data)
    part_1 = part_1_count_thy_blessed_trees(grid)
    part_2 = part_2_spinning_around_the_christmas_tree(grid)
    print(f"Part 1: Found {part_1} squares")
    print(f"Part 2: Found {part_2} squares")


if __name__ == "__main__":
    main()
