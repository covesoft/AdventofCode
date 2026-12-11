# Advent of Code - 2021 - Day 09
# Smoke Basin

from pathlib import Path
from collections.abc import Iterator
from math import prod

# Constants and type aliases

type Point = tuple[int, int]
type Height = int
type HeightMap = list[list[Height]]

DIRECTIONS: tuple[Point, ...] = (
    (0, -1),  # North
    (1, 0),   # East
    (0, 1),   # South
    (-1, 0),  # West
)


def parse_input(data: str) -> HeightMap:
    """Parse the heightmap into a rectangular grid of integers."""
    return [
        [int(char) for char in row]
        for row in data.strip().splitlines()
    ]


def load_input() -> HeightMap:
    """Load the heightmap from the puzzle directory."""
    return parse_input(Path(__file__).with_name("input.txt").read_text())


# Shared grid utilities

def in_bounds(grid: HeightMap, point: Point) -> bool:
    """Determine whether a point lies within the heightmap."""
    x, y = point
    return (
        0 <= y < len(grid)
        and 0 <= x < len(grid[y])
    )


def get_height(grid: HeightMap, point: Point) -> Height:
    """Retrieve the height at a given point."""
    x, y = point
    return grid[y][x]


def iter_points(grid: HeightMap) -> Iterator[tuple[Point, Height]]:
    """Yield every coordinate and its corresponding height."""
    for y, row in enumerate(grid):
        for x, height in enumerate(row):
            yield (x, y), height


def get_neighbors(grid: HeightMap, point: Point) -> list[Point]:
    """Return all valid orthogonally adjacent points."""
    x, y = point
    neighbors: list[Point] = []

    for dx, dy in DIRECTIONS:
        neighbor = (x + dx, y + dy)

        if in_bounds(grid, neighbor):
            neighbors.append(neighbor)

    return neighbors


def is_low_point(grid: HeightMap, point: Point) -> bool:
    """Determine whether a point is lower than all its neighbors."""
    my_value = get_height(grid, point)
    my_neighbors = get_neighbors(grid, point)

    return all(
        my_value < get_height(grid, neighbor)
        for neighbor in my_neighbors
    )


def solve_A(grid: HeightMap) -> int:
    """Calculate the sum of the risk levels of all low points."""
    points = iter_points(grid)
    low_points = [
        height for point, height in points
        if is_low_point(grid, point)
    ]
    return len(low_points) + sum(low_points)


# Part B

def get_basin_size(grid: HeightMap, point: Point) -> int:
    """Calculate the size of the basin associated with a low point."""
    visited: set[Point] = set()
    pending: list[Point] = [point]

    while pending:
        current = pending.pop()

        if current in visited or get_height(grid, current) == 9:
            continue

        visited.add(current)

        pending.extend(
            neighbor
            for neighbor in get_neighbors(grid, current)
            if neighbor not in visited
        )

    return len(visited)


def solve_B1(grid: HeightMap) -> int:
    """Return the product of the three largest basin sizes."""
    basin_sizes = sorted(
        (
            get_basin_size(grid, point)
            for point, _ in iter_points(grid)
            if is_low_point(grid, point)
        ),
        reverse=True,
    )

    return prod(basin_sizes[:3])

from heapq import nlargest

def solve_B2(grid: HeightMap) -> int:
    """Return the product of the three largest basin sizes."""
    basin_sizes = (
        get_basin_size(grid, point)
        for point, _ in iter_points(grid)
        if is_low_point(grid, point)
    )

    return prod(nlargest(3, basin_sizes))

# Testing

TEST_DATA = """\
2199943210
3987894921
9856789892
8767896789
9899965678
"""


def run_tests_parser() -> None:
    """Test heightmap parsing."""
    grid = parse_input(TEST_DATA)

    assert len(grid) == 5
    assert all(len(row) == 10 for row in grid)
    assert grid[0] == [2, 1, 9, 9, 9, 4, 3, 2, 1, 0]
    assert grid[-1] == [9, 8, 9, 9, 9, 6, 5, 6, 7, 8]

    # Synthetic examples
    assert parse_input("") == []
    assert parse_input("5") == [[5]]
    assert parse_input("123") == [[1, 2, 3]]
    assert parse_input("1\n2\n3") == [[1], [2], [3]]
    assert parse_input("12\n34") == [[1, 2], [3, 4]]
    assert parse_input("\n12\n34\n") == [[1, 2], [3, 4]]

    print("Parser tests passed.")


def run_tests_grid() -> None:
    """Test coordinate handling and heightmap navigation."""
    grid = parse_input("123\n456\n789")

    # Bounds checking
    assert in_bounds(grid, (0, 0))
    assert in_bounds(grid, (2, 2))
    assert not in_bounds(grid, (-1, 0))
    assert not in_bounds(grid, (0, -1))
    assert not in_bounds(grid, (3, 0))
    assert not in_bounds(grid, (0, 3))
    assert not in_bounds([], (0, 0))

    # Height retrieval
    assert get_height(grid, (0, 0)) == 1
    assert get_height(grid, (2, 0)) == 3
    assert get_height(grid, (0, 2)) == 7
    assert get_height(grid, (1, 1)) == 5

    # Coordinate iteration
    assert list(iter_points([])) == []
    assert list(iter_points([[5]])) == [((0, 0), 5)]

    assert list(iter_points([[1, 2], [3, 4]])) == [
        ((0, 0), 1),
        ((1, 0), 2),
        ((0, 1), 3),
        ((1, 1), 4),
    ]

    # Non-square heightmap
    rectangular = parse_input("1234\n5678")

    assert in_bounds(rectangular, (3, 1))
    assert not in_bounds(rectangular, (1, 3))
    assert get_height(rectangular, (3, 1)) == 8

    print("Grid utility tests passed.")


def run_tests_neighbors() -> None:
    """Test orthogonal adjacency and boundary handling."""
    grid = parse_input("123\n456\n789")

    # Interior
    assert set(get_neighbors(grid, (1, 1))) == {
        (1, 0), (2, 1), (1, 2), (0, 1)
    }

    # Corners
    assert set(get_neighbors(grid, (0, 0))) == {
        (1, 0), (0, 1)
    }
    assert set(get_neighbors(grid, (2, 2))) == {
        (2, 1), (1, 2)
    }

    # Edges
    assert set(get_neighbors(grid, (1, 0))) == {
        (0, 0), (2, 0), (1, 1)
    }

    # Single cell
    assert get_neighbors([[5]], (0, 0)) == []

    # Single row
    assert set(get_neighbors([[1, 2, 3]], (1, 0))) == {
        (0, 0), (2, 0)
    }

    # Single column
    assert set(get_neighbors([[1], [2], [3]], (0, 1))) == {
        (0, 0), (0, 2)
    }

    print("Neighbor tests passed.")


def run_tests_low_points() -> None:
    """Test identification of local height minima."""
    grid = parse_input(TEST_DATA)

    # Official example
    assert is_low_point(grid, (1, 0))
    assert is_low_point(grid, (9, 0))
    assert is_low_point(grid, (2, 2))
    assert is_low_point(grid, (6, 4))

    assert not is_low_point(grid, (0, 0))
    assert not is_low_point(grid, (2, 0))

    low_points = {
        point
        for point, _ in iter_points(grid)
        if is_low_point(grid, point)
    }

    assert low_points == {
        (1, 0), (9, 0), (2, 2), (6, 4)
    }

    # Interior minimum
    assert is_low_point(
        parse_input("222\n212\n222"), (1, 1)
    )

    # Equal neighbors disqualify a point
    assert not is_low_point(
        parse_input("222\n222\n222"), (1, 1)
    )

    # Diagonal neighbors do not count
    assert is_low_point(
        parse_input("020\n212\n020"), (1, 1)
    )

    # Boundary minimum
    assert is_low_point(parse_input("123"), (0, 0))
    assert not is_low_point(parse_input("123"), (2, 0))

    # Single cell
    assert is_low_point([[5]], (0, 0))

    # Input immutability
    assert grid == parse_input(TEST_DATA)

    print("Low point tests passed.")


def run_tests_A() -> None:
    """Test the total risk level calculation."""
    grid = parse_input(TEST_DATA)

    # Official example
    assert solve_A(grid) == 15

    # Synthetic examples
    assert solve_A([]) == 0
    assert solve_A([[0]]) == 1
    assert solve_A([[5]]) == 6
    assert solve_A([[1, 1, 1]]) == 0
    assert solve_A([[0, 1, 0]]) == 2
    assert solve_A([[1, 2, 1]]) == 4
    assert solve_A(parse_input("222\n212\n222")) == 2

    # Input immutability
    assert grid == parse_input(TEST_DATA)

    print("Part A tests passed.")


def run_tests_basin_size() -> None:
    """Test basin sizes against official and synthetic examples."""
    grid = parse_input(TEST_DATA)

    # Official example
    assert get_basin_size(grid, (1, 0)) == 3
    assert get_basin_size(grid, (9, 0)) == 9
    assert get_basin_size(grid, (2, 2)) == 14
    assert get_basin_size(grid, (6, 4)) == 9

    # Synthetic examples
    assert get_basin_size([[0]], (0, 0)) == 1
    assert get_basin_size([[5]], (0, 0)) == 1
    assert get_basin_size([[0, 1, 2]], (0, 0)) == 3
    assert get_basin_size([[0], [1], [2]], (0, 0)) == 3

    assert get_basin_size(
        parse_input("012\n123\n234"), (0, 0)
    ) == 9

    assert get_basin_size(
        parse_input("999\n909\n999"), (1, 1)
    ) == 1

    # Input immutability
    assert grid == parse_input(TEST_DATA)

    print("Basin size tests passed.")


def run_tests_B() -> None:
    """Test the final Part B calculation."""
    grid = parse_input(TEST_DATA)

    # Official example
    assert solve_B2(grid) == 1134

    solve_B = solve_B1
    # Synthetic examples
    assert solve_B(parse_input("09090")) == 1
    assert solve_B(parse_input("01901901")) == 8
    assert solve_B(parse_input("01901290123")) == 24
    assert solve_B(parse_input("0901901290123")) == 24

    # Input immutability
    assert grid == parse_input(TEST_DATA)

    print("Part B tests passed.")


def main() -> None:
    print("Advent of Code 2021-09")

    grid = load_input()

    width = len(grid[0]) if grid else 0
    height = len(grid)

    print(f"Loaded a {width} x {height} heightmap.")

    run_tests_parser()
    run_tests_grid()
    run_tests_neighbors()

    run_tests_low_points()
    run_tests_A()
    reportA = solve_A(grid)
    print(f"Part A: {reportA}")

    run_tests_basin_size()
    run_tests_B()
    reportB = solve_B2(grid)
    print(f"Part B: {reportB}")


if __name__ == "__main__":
    main()

### EOF ###