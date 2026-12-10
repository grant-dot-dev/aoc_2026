import sys
from pathlib import Path

from utils.read_file import parse_input

HERE = Path(__file__).parent
import copy

sys.setrecursionlimit(10000)

# Directions, in a fixed order. Each is (name, row_change, col_change, opposite_name)
DIRECTIONS = [
    ("U", -1, 0, "D"),
    ("R", 0, 1, "L"),
    ("D", 1, 0, "U"),
    ("L", 0, -1, "R"),
]

# Which shape you get from a pair of directions (always written in U, R, D, L order)
SHAPE_FROM_DIRECTIONS = {
    "UD": "|",
    "RL": "-",
    "RD": "F",
    "DL": "7",
    "UR": "L",
    "UL": "J",
}

# Which directions each known shape connects to
DIRECTIONS_FROM_SHAPE = {
    "|": "UD",
    "-": "RL",
    "F": "RD",
    "7": "DL",
    "L": "UR",
    "J": "UL",
}

PRINT_COST = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def read_grid(lines):
    grid = []
    for line in lines:
        grid.append(list(line))
    return grid


def is_inside(grid, row, col):
    if row < 0 or row >= len(grid):
        return False
    return not (col < 0 or col >= len(grid[0]))


def can_connect(grid, possible, row, col, direction):
    """Could the damaged tile at (row, col) connect in this direction?"""
    _, row_change, col_change, opposite_name = direction
    neighbour_row = row + row_change
    neighbour_col = col + col_change

    if not is_inside(grid, neighbour_row, neighbour_col):
        return False

    neighbour = grid[neighbour_row][neighbour_col]

    if neighbour == "#":
        return False

    if neighbour == ".":
        # Neighbour is also damaged - it must still be able to connect back to us
        return opposite_name in possible[(neighbour_row, neighbour_col)]

    # Neighbour is a known trace - it must already connect back to us
    return opposite_name in DIRECTIONS_FROM_SHAPE[neighbour]


def must_connect(grid, row, col, direction):
    """Is a known trace next door already pointing at this tile?"""
    _, row_change, col_change, opposite_name = direction
    neighbour_row = row + row_change
    neighbour_col = col + col_change

    if not is_inside(grid, neighbour_row, neighbour_col):
        return False

    neighbour = grid[neighbour_row][neighbour_col]
    if neighbour in DIRECTIONS_FROM_SHAPE:
        return opposite_name in DIRECTIONS_FROM_SHAPE[neighbour]
    return False


def propagate(grid):
    possible = {}
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if grid[row][col] == ".":
                possible[(row, col)] = "URDL"

    something_changed = True
    while something_changed:
        something_changed = False

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] != ".":
                    continue

                still_possible = ""
                forced = ""
                for direction in DIRECTIONS:
                    if can_connect(grid, possible, row, col, direction):
                        still_possible += direction[0]
                    if must_connect(grid, row, col, direction):
                        forced += direction[0]

                # A trace needs exactly two connections
                if len(still_possible) < 2 or len(forced) > 2:
                    return None

                if still_possible != possible[(row, col)]:
                    possible[(row, col)] = still_possible
                    something_changed = True

                if len(forced) == 2:
                    grid[row][col] = SHAPE_FROM_DIRECTIONS[forced]
                    something_changed = True
                elif len(still_possible) == 2:
                    grid[row][col] = SHAPE_FROM_DIRECTIONS[still_possible]
                    something_changed = True

    return possible


def find_closed_loops(grid):
    max_steps = len(grid) * len(grid[0]) + 1
    visited = {}
    loop_lengths = []

    for start_row in range(len(grid)):
        for start_col in range(len(grid[0])):
            start_shape = grid[start_row][start_col]
            if start_shape not in DIRECTIONS_FROM_SHAPE:
                continue
            if (start_row, start_col) in visited:
                continue

            row = start_row
            col = start_col
            heading = DIRECTIONS_FROM_SHAPE[start_shape][0]
            length = 0

            while length < max_steps:
                visited[(row, col)] = True
                length += 1

                # Take one step in the direction we're heading
                for direction in DIRECTIONS:
                    if direction[0] == heading:
                        row += direction[1]
                        col += direction[2]
                        came_from = direction[3]

                if not is_inside(grid, row, col):
                    break

                shape = grid[row][col]
                if shape not in DIRECTIONS_FROM_SHAPE:
                    break  # hit a damaged tile or an obstruction: this chain is still open

                if row == start_row and col == start_col:
                    loop_lengths.append(length)
                    break

                connections = DIRECTIONS_FROM_SHAPE[shape]
                if came_from not in connections:
                    break  # shouldn't happen, but don't loop forever
                if connections[0] == came_from:
                    heading = connections[1]
                else:
                    heading = connections[0]

    return loop_lengths


def candidate_shapes(grid, possible, row, col):
    still_possible = ""
    forced = ""
    for direction in DIRECTIONS:
        if can_connect(grid, possible, row, col, direction):
            still_possible += direction[0]
        if must_connect(grid, row, col, direction):
            forced += direction[0]

    shapes = []
    for first in range(len(still_possible)):
        for second in range(first + 1, len(still_possible)):
            pair = still_possible[first] + still_possible[second]
            # The pair has to include every direction that is forced
            includes_forced = True
            for letter in forced:
                if letter not in pair:
                    includes_forced = False
            if includes_forced:
                shapes.append(SHAPE_FROM_DIRECTIONS[pair])
    return shapes


def search(grid, total_tiles, stats):
    possible = propagate(grid)
    if possible is None:
        return None

    loop_lengths = find_closed_loops(grid)
    for length in loop_lengths:
        if length < total_tiles:
            return None  # a loop closed without covering the whole board
    for length in loop_lengths:
        if length == total_tiles:
            return grid  # one loop through every tile - done

    # Pick the damaged tile with the fewest options left
    best_row = -1
    best_col = -1
    best_shapes = None
    for row, col in possible:
        if grid[row][col] != ".":
            continue
        shapes = candidate_shapes(grid, possible, row, col)
        if best_shapes is None or len(shapes) < len(best_shapes):
            best_row = row
            best_col = col
            best_shapes = shapes

    if best_shapes is None:
        return None  # nothing left to guess, but no single loop either

    for shape in best_shapes:
        stats["guesses"] += 1
        trial = copy.deepcopy(grid)
        trial[best_row][best_col] = shape
        result = search(trial, total_tiles, stats)
        if result is not None:
            return result

    return None


def print_time(grid):
    total = 0
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            shape = grid[row][col]
            if shape in PRINT_COST:
                position_factor = 1 + row + (1000 * col)
                total += PRINT_COST[shape] * position_factor
    return total


def part1(text):
    grid = read_grid(text)
    propagate(grid)
    return print_time(grid)


def part2(text):
    grid = read_grid(text)

    total_tiles = 0
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if grid[row][col] != "#":
                total_tiles += 1

    stats = {"guesses": 0}
    finished = search(grid, total_tiles, stats)
    print("Guesses made:", stats["guesses"], file=sys.stderr)

    if finished is None:
        print("No single loop found!", file=sys.stderr)
        return None
    return print_time(finished)


if __name__ == "__main__":
    puzzle_input = parse_input(HERE / "input.txt")
    print("Part 1:", part1(puzzle_input))
    print("Part 2:", part2(puzzle_input))
