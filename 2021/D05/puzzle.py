# Advent of Code - 2021 - Day 05
# Hydrothermal Venture

from pathlib import Path
from collections import Counter

# Constants and type aliases

OVERLAP_THRESHOLD = 2

type Point = tuple[int, int]
type Line = tuple[Point, Point]
type VentMap = dict[Point, int]


def parse_input(data: str) -> list[Line]:
    """Parse hydrothermal vent line segments."""
    lines: list[Line] = []

    for row in data.strip().splitlines():
        start, end = row.split(" -> ")

        x1, y1 = map(int, start.split(","))
        x2, y2 = map(int, end.split(","))

        lines.append(((x1, y1), (x2, y2)))

    return lines


def load_input() -> list[Line]:
    """Load vent line segments from the puzzle directory."""
    return parse_input(Path(__file__).with_name("input.txt").read_text())


# Shared helpers

def is_straight(line: Line) -> bool:
    """Determine whether a line is horizontal or vertical."""
    (x1, y1), (x2, y2) = line
    return x1 == x2 or y1 == y2


def get_points_A(line: Line) -> list[Point]:
    """Return all points along a horizontal or vertical line."""
    (x1, y1), (x2, y2) = line

    if y1 == y2:
        # Horizontal: x changes, y remains constant.
        step = 1 if x2 >= x1 else -1
        return [(x, y1) for x in range(x1, x2 + step, step)]

    if x1 == x2:
        # Vertical: y changes, x remains constant.
        step = 1 if y2 >= y1 else -1
        return [(x1, y) for y in range(y1, y2 + step, step)]

    raise ValueError("Line must be horizontal or vertical.")


def count_overlaps(vents: VentMap) -> int:
    """Count points covered by at least two vent lines."""
    return sum(count >= OVERLAP_THRESHOLD for count in vents.values())
    return sum(
        1 for count in vents.values()
        if count >= OVERLAP_THRESHOLD
    )

# Part A

def solve_A(lines: list[Line]) -> int:
    """Count overlapping horizontal and vertical vent lines."""
    vents: VentMap = {}

    # Identify eligible lines.
    straight_lines: list[Line] = [
        line for line in lines if is_straight(line)
    ]

    # Visit every point along each eligible line.
    for line in straight_lines:
        points: list[Point] = get_points_A(line)

        # Update the dictionary for each visited point.
        for point in points:
            vents[point] = vents.get(point, 0) + 1

    # Count coordinates meeting the overlap threshold.
    answer = count_overlaps(vents)
    return answer

    # Alternative functional implementation (unreachable).
    return count_overlaps(Counter(point for line in lines if is_straight(line) for point in get_points_A(line)))
    return count_overlaps(
    Counter(
        point
        for line in lines
        if is_straight(line)
        for point in get_points_A(line)
    )
)

def get_points_B(line: Line) -> list[Point]:
    """Return all points along a line according to Part B rules."""
    (x1, y1), (x2, y2) = line

    # Reuse Part A for horizontal and vertical lines.
    if is_straight(line):
        return get_points_A(line)

    # Diagonal (45-degree)
    steps = abs(x2 - x1)

    x_step = 1 if x2 > x1 else -1
    y_step = 1 if y2 > y1 else -1

    points: list[Point] = []
    x, y = x1, y1

    for _ in range(steps + 1):
        points.append((x, y))
        x += x_step
        y += y_step

    return points


def solve_B(lines: list[Line]) -> int:
    """Count overlapping vent lines according to Part B rules."""
    return count_overlaps(
        Counter(
            point
            for line in lines
            for point in get_points_B(line)
        )
    )

# Testing

TEST_DATA = """\
0,9 -> 5,9
8,0 -> 0,8
9,4 -> 3,4
2,2 -> 2,1
7,0 -> 7,4
6,4 -> 2,0
0,9 -> 2,9
3,4 -> 1,4
0,0 -> 8,8
5,5 -> 8,2
"""


def run_tests_parser() -> None:
    """Test parsing of hydrothermal vent line segments."""
    lines = parse_input(TEST_DATA)

    assert len(lines) == 10
    assert lines[0] == ((0, 9), (5, 9))
    assert lines[1] == ((8, 0), (0, 8))
    assert lines[-1] == ((5, 5), (8, 2))

    # Synthetic examples
    assert parse_input("") == []
    assert parse_input("12,34 -> 56,78") == [
        ((12, 34), (56, 78))
    ]

    print("Parser tests passed.")


def run_tests_is_straight() -> None:
    """Test horizontal and vertical line detection."""
    # Horizontal lines
    assert is_straight(((0, 0), (5, 0)))
    assert is_straight(((5, 0), (0, 0)))

    # Vertical lines
    assert is_straight(((0, 0), (0, 5)))
    assert is_straight(((0, 5), (0, 0)))

    # Non-horizontal and non-vertical lines
    assert not is_straight(((0, 0), (5, 5)))
    assert not is_straight(((5, 0), (0, 5)))

    # Single-point line
    assert is_straight(((3, 3), (3, 3)))

    print("Straight line detection tests passed.")


def run_tests_get_points_A() -> None:
    """Test enumeration of horizontal and vertical line points."""
    # Horizontal line
    assert get_points_A(((1, 2), (4, 2))) == [
        (1, 2), (2, 2), (3, 2), (4, 2)
    ]

    # Reversed horizontal line
    assert get_points_A(((4, 2), (1, 2))) == [
        (4, 2), (3, 2), (2, 2), (1, 2)
    ]

    # Vertical line
    assert get_points_A(((2, 1), (2, 4))) == [
        (2, 1), (2, 2), (2, 3), (2, 4)
    ]

    # Reversed vertical line
    assert get_points_A(((2, 4), (2, 1))) == [
        (2, 4), (2, 3), (2, 2), (2, 1)
    ]

    # Single-point line
    assert get_points_A(((3, 3), (3, 3))) == [
        (3, 3)
    ]

    # Adjacent points
    assert get_points_A(((0, 0), (1, 0))) == [
        (0, 0), (1, 0)
    ]

    print("Part A point enumeration tests passed.")


def run_tests_count_overlaps() -> None:
    """Test counting of overlapping vent positions."""
    assert count_overlaps({}) == 0

    assert count_overlaps({
        (0, 0): 1,
        (1, 0): 1,
    }) == 0

    assert count_overlaps({
        (0, 0): 1,
        (1, 0): 2,
        (2, 0): 3,
        (3, 0): 5,
    }) == 3

    assert count_overlaps({
        (0, 0): 100,
    }) == 1

    print("Overlap counting tests passed.")


def run_tests_A() -> None:
    """Test Part A against official and synthetic examples."""
    # Official example
    lines = parse_input(TEST_DATA)
    assert solve_A(lines) == 5

    # Empty input
    assert solve_A([]) == 0

    # Single line
    assert solve_A([
        ((0, 0), (3, 0)),
    ]) == 0

    # Two intersecting lines
    assert solve_A([
        ((0, 1), (2, 1)),
        ((1, 0), (1, 2)),
    ]) == 1

    # Partially overlapping lines
    assert solve_A([
        ((0, 0), (4, 0)),
        ((2, 0), (6, 0)),
    ]) == 3

    # Identical lines
    assert solve_A([
        ((0, 0), (3, 0)),
        ((0, 0), (3, 0)),
    ]) == 4

    # Reversed identical lines
    assert solve_A([
        ((0, 0), (3, 0)),
        ((3, 0), (0, 0)),
    ]) == 4

    # Three lines intersecting at one point
    assert solve_A([
        ((0, 1), (2, 1)),
        ((1, 0), (1, 2)),
        ((1, 1), (1, 1)),
    ]) == 1

    # Ignore non-horizontal and non-vertical lines
    assert solve_A([
        ((0, 0), (2, 2)),
        ((0, 2), (2, 0)),
    ]) == 0

    # Input immutability
    assert lines == parse_input(TEST_DATA)

    print("Part A tests passed.")


def run_tests_get_points_B() -> None:
    """Test point enumeration according to Part B rules."""
    # Preserve Part A behavior
    assert get_points_B(((1, 2), (4, 2))) == [
        (1, 2), (2, 2), (3, 2), (4, 2)
    ]

    assert get_points_B(((2, 4), (2, 1))) == [
        (2, 4), (2, 3), (2, 2), (2, 1)
    ]

    assert get_points_B(((3, 3), (3, 3))) == [
        (3, 3)
    ]

    # Add rule-specific tests after reading Part B.

    print("Part B point enumeration tests passed.")


def run_tests_B() -> None:
    """Test Part B against official and synthetic examples."""
    # Official example
    lines = parse_input(TEST_DATA)
    assert solve_B(lines) == 12

    # Empty input
    assert solve_B([]) == 0

    # Preserve Part A behavior
    assert solve_B([
        ((0, 1), (2, 1)),
        ((1, 0), (1, 2)),
    ]) == 1

    assert solve_B([
        ((0, 0), (3, 0)),
        ((3, 0), (0, 0)),
    ]) == 4

    # Add rule-specific tests after reading Part B.
    # Southeast
    assert get_points_B(((1, 1), (3, 3))) == [
        (1, 1), (2, 2), (3, 3)
    ]

    # Northwest
    assert get_points_B(((3, 3), (1, 1))) == [
        (3, 3), (2, 2), (1, 1)
    ]

    # Northeast
    assert get_points_B(((1, 3), (3, 1))) == [
        (1, 3), (2, 2), (3, 1)
    ]

    # Southwest
    assert get_points_B(((3, 1), (1, 3))) == [
        (3, 1), (2, 2), (1, 3)
    ]

    # Input immutability
    assert lines == parse_input(TEST_DATA)

    print("Part B tests passed.")


def main() -> None:
    print("Advent of Code 2021-05")

    lines = load_input()

    print(f"Loaded {len(lines)} vent line segments.")

    run_tests_parser()

    run_tests_is_straight()
    run_tests_get_points_A()
    run_tests_count_overlaps()

    run_tests_A()
    reportA = solve_A(lines)
    print(f"Part A: {reportA}")

    run_tests_get_points_B()
    run_tests_B()
    reportB = solve_B(lines)
    print(f"Part B: {reportB}")


if __name__ == "__main__":
    main()

### EOF ###