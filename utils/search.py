import re


def find_all(grid: list[list[str]], char: str) -> list[tuple[int, int]]:
    """Return (row, col) for every cell equal to `char`."""
    return [
        (r, c)
        for r, row in enumerate(grid)
        for c, cell in enumerate(row)
        if cell == char
    ]


def find_all_in_str(input: str, char: str) -> list[int]:
    """Return the index of every character equal to `char`."""
    return [i for i, c in enumerate(input) if c == char]


AT = re.compile(r"(\w+) is at (-?\d+),(-?\d+)")
OFFSET = re.compile(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)")
BETWEEN = re.compile(r"(\w+) is between (\w+) and (\w+)")


def parse_rules(lines: list[str]) -> dict[str, tuple]:
    rules: dict[str, tuple] = {}
    for line in lines:
        line = line.strip()
        if m := AT.fullmatch(line):
            name, x, y = m.groups()
            rules[name] = ("at", int(x), int(y))
        elif m := OFFSET.fullmatch(line):
            name, dx, dy, ref = m.groups()
            rules[name] = ("offset", int(dx), int(dy), ref)
        elif m := BETWEEN.fullmatch(line):
            name, a, b = m.groups()
            rules[name] = ("between", a, b)
    return rules
