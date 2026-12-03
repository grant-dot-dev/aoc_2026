def find_all(grid: list[list[str]], char: str) -> list[tuple[int, int]]:
    """Return (row, col) for every cell equal to `char`."""
    return [
        (r, c)
        for r, row in enumerate(grid)
        for c, cell in enumerate(row)
        if cell == char
    ]
