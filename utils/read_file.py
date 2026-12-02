from pathlib import Path
from typing import Literal, overload


@overload
def parse_input(filename: str | Path, lines: Literal[True] = True) -> list[str]: ...
@overload
def parse_input(filename: str | Path, lines: Literal[False]) -> str: ...


def parse_input(filename: str | Path, lines: bool = True) -> list[str] | str:
    with open(filename, "r", encoding="utf-8") as file:
        content = file.read()
    return content.splitlines() if lines else content
