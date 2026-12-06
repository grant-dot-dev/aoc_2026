from collections import deque
from collections.abc import Iterable
from itertools import product
from pathlib import Path

from utils.read_file import parse_input

HERE = Path(__file__).parent
Graph = dict[str, set[str]]
Point = tuple[int, int]


def build_graph(lines: list[str]) -> Graph:
    """Parse light-to-light connections, storing both directions."""
    graph: Graph = {}

    for line in lines:
        light, connected_lights = line.split("-")
        graph.setdefault(light, set())

        for neighbour in connected_lights.split(","):
            graph[light].add(neighbour)
            graph.setdefault(neighbour, set()).add(light)

    return graph


def distance_map(
    graph: Graph,
    starts: Iterable[str],
) -> dict[str, int]:
    """Return the shortest distance from each light to any starting light."""
    queue = deque(starts)
    distances = {light: 0 for light in queue}

    while queue:
        light = queue.popleft()

        for neighbour in graph[light]:
            if neighbour not in distances:
                distances[neighbour] = distances[light] + 1
                queue.append(neighbour)

    return distances


def part_1(lines: list[str]) -> str:
    graph = build_graph(lines)

    boundary_lights = [
        light for light, neighbours in graph.items() if len(neighbours) < 4
    ]
    distances = distance_map(graph, boundary_lights)

    largest_distance = max(distances.values())
    centre_lights = [
        light
        for light, distance in distances.items()
        if distance == largest_distance
    ]

    if len(centre_lights) != 1:
        raise ValueError(
            f"Expected one centre light, found {len(centre_lights)}"
        )

    return centre_lights[0]


def find_coordinates(
    graph: Graph,
) -> dict[str, Point]:
    """Grid coordinates for every light, up to rotation/reflection/translation."""
    corners = [light for light, neighbours in graph.items() if len(neighbours) == 2]
    if len(corners) < 2:
        raise ValueError("Expected at least two corner lights")

    first_corner = corners[0]
    distance_from_first = distance_map(graph, [first_corner])

    # The nearest other corner is adjacent; the furthest is opposite.
    adjacent_distance = min(
        distance_from_first[corner]
        for corner in corners
        if corner != first_corner
    )
    second_corner = next(
        corner
        for corner in corners
        if corner != first_corner
        and distance_from_first[corner] == adjacent_distance
    )
    distance_from_second = distance_map(graph, [second_corner])

    return {
        light: (
            (
                distance_from_first[light]
                - distance_from_second[light]
                + adjacent_distance
            )
            // 2,
            (
                distance_from_first[light]
                + distance_from_second[light]
                - adjacent_distance
            )
            // 2,
        )
        for light in graph
    }


def transform_point(
    point: Point,
    swap_axes: bool,
    flip_x: int,
    flip_y: int,
) -> Point:
    x, y = point
    if swap_axes:
        x, y = y, x
    return flip_x * x, flip_y * y


def orient_grid(
    coordinates: dict[str, Point],
    anchors: dict[str, Point],
) -> dict[str, Point]:
    """Apply the single rotation/reflection/translation matching all anchors."""
    if not anchors:
        raise ValueError("At least one anchor light is required")

    anchor_items = list(anchors.items())
    first_light, first_target = anchor_items[0]
    remaining_anchors = anchor_items[1:]

    # There are eight ways a grid can be reflected or rotated:
    # swap axes or not, then flip each axis independently.
    for swap_axes, flip_x, flip_y in product(
        (False, True),
        (-1, 1),
        (-1, 1),
    ):
        transformed_first = transform_point(
            coordinates[first_light],
            swap_axes,
            flip_x,
            flip_y,
        )
        offset = (
            first_target[0] - transformed_first[0],
            first_target[1] - transformed_first[1],
        )

        def place(point: Point) -> Point:
            x, y = transform_point(point, swap_axes, flip_x, flip_y)
            return x + offset[0], y + offset[1]

        if all(place(coordinates[light]) == target for light, target in remaining_anchors):
            return {
                light: place(point)
                for light, point in coordinates.items()
            }

    raise ValueError("No orientation matches the anchor lights")


def part_2(
    lines: list[str],
    anchors: dict[str, tuple[int, int]],
    target: str,
) -> str:
    graph = build_graph(lines)
    coordinates = find_coordinates(graph)
    x, y = orient_grid(coordinates, anchors)[target]
    return f"{x},{y}"


def main():
    lines = parse_input(HERE / "input.txt")
    print(f"Part 1: {part_1(lines)}")
    anchor_targets = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
    print(f"Part 2: {part_2(lines, anchor_targets, '2026')}")


if __name__ == "__main__":
    main()
