import re
import time
from contextlib import contextmanager
from pathlib import Path

import sympy as sp
from utils.read_file import parse_input

HERE = Path(__file__).parent

ABSOLUTE_POSITION = re.compile(r"([A-Z]+) is at (-?\d+),(-?\d+)")
OFFSET_REX = re.compile(r"([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)")
BETWEEN_REX = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")


@contextmanager
def timed(label: str):
    start = time.perf_counter()
    yield
    elapsed = time.perf_counter() - start
    print(f"{label}: {elapsed * 1000:.2f} ms")


def equations_for(line: str) -> list[sp.Expr]:
    """Convert one location instruction into linear equations."""
    if match := ABSOLUTE_POSITION.fullmatch(line):
        name, x, y = match.groups()
        px, py = sp.symbols(f"x_{name} y_{name}")
        return [px - int(x), py - int(y)]

    if match := OFFSET_REX.fullmatch(line):
        name, dx, dy, origin = match.groups()
        px, py = sp.symbols(f"x_{name} y_{name}")
        ox, oy = sp.symbols(f"x_{origin} y_{origin}")
        return [
            px - ox - int(dx),
            py - oy - int(dy),
        ]

    if match := BETWEEN_REX.fullmatch(line):
        name, first, second = match.groups()
        px, py = sp.symbols(f"x_{name} y_{name}")
        ax, ay = sp.symbols(f"x_{first} y_{first}")
        bx, by = sp.symbols(f"x_{second} y_{second}")
        return [
            2 * px - ax - bx,
            2 * py - ay - by,
        ]

    raise ValueError(f"Unrecognised instruction: {line!r}")


def solve_locations(lines: list[str]) -> dict[str, tuple[int, int]]:
    """Solve all instructions and return uniquely determined integer locations."""
    with timed("Parse equations"):
        lines = [line.strip() for line in lines if line.strip()]
        equations = [equation for line in lines for equation in equations_for(line)]

        coordinate_variables = sorted(
            set().union(*(eq.free_symbols for eq in equations)),
            key=str,
        )

        names = {name for line in lines for name in re.findall(r"[A-Z]+", line)}

    with timed("Build matrix"):
        matrix, constants = sp.linear_eq_to_matrix(equations, coordinate_variables)

    with timed("Linear solve"):
        solution_set = sp.linsolve((matrix, constants), coordinate_variables)

    with timed("Extract coordinates"):
        solution_values = next(iter(solution_set))
        solution = dict(zip(coordinate_variables, solution_values))
        locations: dict[str, tuple[int, int]] = {}

        for name in names:
            x_symbol, y_symbol = sp.symbols(f"x_{name} y_{name}")
            x = solution.get(x_symbol, x_symbol)
            y = solution.get(y_symbol, y_symbol)

            # Exclude coordinates that are unresolved or non-integer.
            if (
                not x.free_symbols
                and not y.free_symbols
                and x.is_Integer
                and y.is_Integer
            ):
                locations[name] = (int(x), int(y))

    return locations


def main():
    with timed("Solve"):
        locations = solve_locations(parse_input(HERE / "input.txt"))

    for part, target in ((1, "SHOVEL"), (2, "X")):
        with timed(f"Part {part}"):
            print(f"Part {part}: {locations[target][0]},{locations[target][1]}")


if __name__ == "__main__":
    main()
