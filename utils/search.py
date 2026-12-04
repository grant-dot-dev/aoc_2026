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
