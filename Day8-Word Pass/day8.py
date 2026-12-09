from bisect import bisect_right
from pathlib import Path

HERE = Path(__file__).parent


def brute_force_part1(seed: str, start: int, length: int) -> dict[str, str]:

    take = 1
    idx = 0
    while len(seed) < start + length:
        seed = seed + seed[idx : idx + take][::-1]
        take += 1
        idx += 1

    password = seed[start - 1 : start + length - 1]
    return {"password": password}


def char_at(seed: str, index_being_traced: int) -> str:
    """Return the character at 0-based `position` of the infinite string."""
    seed_len = len(seed)

    # Keep tracing back while the position is past the original seed
    while index_being_traced >= seed_len:
        # Step 1: which chunk is this position in?
        # String length after N chunks = seed_len + N*(N+1)//2
        # Find the first N where that length is bigger than `position`.
        chunk_no = bisect_right(
            range(index_being_traced + 2),
            index_being_traced,
            key=lambda n: seed_len + n * (n + 1) // 2,
        )

        # Step 2: where was this character copied from?
        chunk_start = (
            seed_len + chunk_no * (chunk_no - 1) // 2
        )  # where the chunk begins

        offset_in_chunk = index_being_traced - chunk_start
        source_start = chunk_no - 1  # the chunk copies from here...
        # ...but reversed, so flip the offset
        index_being_traced = source_start + (chunk_no - 1 - offset_in_chunk)

    return seed[index_being_traced]


def get_password(seed: str, start: int, length: int) -> str:
    # start is 1-based, so subtract 1
    return "".join(char_at(seed, start - 1 + i) for i in range(length))


def main():
    lines = []
    with open(HERE / "input.txt") as f:
        lines = f.read().splitlines()

    seed = lines[0].split(":")[1].strip()
    start = int(lines[1].split(":")[1].strip())
    length = int(lines[2].split(":")[1].strip())
    print(f"Part 1: {brute_force_part1(seed, start, length)}")
    print(f"Part-2:{get_password(seed, 100_000_000_000_000 + start, length)}")


if __name__ == "__main__":
    print(main())
