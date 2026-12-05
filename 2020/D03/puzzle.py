# Advent of Code - 2020 - Day 3

from pathlib import Path
from math import prod

TREE = "#"
GROUND = "."

ROUTES: tuple[tuple[int, int], ...] = (
    (1, 1),
    (3, 1),
    (5, 1),
    (7, 1),
    (1, 2),
)

def load_input() -> list[str]:
    """Load the input file as rows of terrain."""
    return Path(__file__).with_name("input.txt").read_text().splitlines()


class TreeGrid:
    """A forest grid that repeats indefinitely to the right."""

    def __init__(self, data: list[str]) -> None:
        self._grid: list[str] = data # underscore so I don't touch it directly
        self.height: int = len(data)
        self.width: int = len(data[0])

    def is_tree(self, x: int, y: int) -> bool:
        """Check whether a coordinate contains a tree."""
        return self._grid[y][x % self.width] == TREE

    def count_trees(self, dx: int, dy: int) -> int:
        """Count trees encountered while traversing a slope."""
        x, y = 0, 0
        trees = 0
        assert not self.is_tree(x, y)

        while y + dy < self.height:
            x, y = x + dx, y + dy
            trees += int(self.is_tree(x, y))

        return trees

    def count_trees2(self, dx: int, dy: int) -> int:
        """Count trees encountered while traversing a slope."""
        x = 0
        trees = 0

        for y in range(dy, self.height, dy):
            x += dx
            trees += int(self.is_tree(x, y))

        return trees

    def count_trees3(self, dx: int, dy: int) -> int:
        """Count trees encountered while traversing a slope."""
        return sum(
            self.is_tree(step * dx, y)
            for step, y in enumerate(
                range(dy, self.height, dy),
                start=1
            )
        )


def get_test_grid() -> TreeGrid:
    """Create a grid from the official puzzle example."""
    data = [
        "..##.......",
        "#...#...#..",
        ".#....#..#.",
        "..#.#...#.#",
        ".#...##..#.",
        "..#.##.....",
        ".#.#.#....#",
        ".#........#",
        "#.##...#...",
        "#...##....#",
        ".#..#...#.#",
    ]

    return TreeGrid(data)


def run_tests_A() -> None:
    """Test grid dimensions, coordinate access, and traversal."""
    grid = get_test_grid()

    # Grid dimensions
    assert grid.width == 11
    assert grid.height == 11

    # Basic coordinate access
    assert grid.is_tree(0, 0) is False
    assert grid.is_tree(2, 0) is True
    assert grid.is_tree(0, 1) is True

    # Horizontal repetition
    assert grid.is_tree(11, 0) is False
    assert grid.is_tree(13, 0) is True
    assert grid.is_tree(24, 0) is True
    assert grid.is_tree(1102, 0) is True

    print("Grid infrastructure tests passed!")

    # Part A traversal
    actual = grid.count_trees(3, 1)
    assert actual == 7, f"Expected 7 trees, got {actual}"

    print("Part A tests passed!")


def run_tests_B() -> None:
    """Test multiple slopes against the official puzzle example."""
    grid = get_test_grid()

    test_cases: dict[tuple[int, int], int] = {
        (1, 1): 2,
        (3, 1): 7,
        (5, 1): 3,
        (7, 1): 4,
        (1, 2): 2,
    }

    answers: list[int] = []

    for (dx, dy), expected in test_cases.items():
        actual = grid.count_trees(dx, dy)
        alternative = grid.count_trees2(dx, dy)
        third = grid.count_trees3(dx, dy)

        assert actual == expected, (
            f"Slope {(dx, dy)}: Expected {expected}, got {actual}"
        )

        assert actual == alternative, (
            f"Slope {(dx, dy)}: Implementations disagree."
        )

        assert actual == third, (
            f"Slope {(dx, dy)}: Implementations disagree."
        )
        answers.append(actual)

    assert prod(answers) == 336

    print("Part B tests passed!")


def main() -> None:
    print("Advent of Code 2020-D03")

    run_tests_A()
    run_tests_B()

    data = load_input()
    grid = TreeGrid(data)

    # Part A - count trees encountered on slope
    reportA = grid.count_trees(3, 1)
    assert reportA == grid.count_trees2(3, 1)
    print(f"Part A: Encountered {reportA} trees.")

    # Part B - check multiple paths
    answers = [
        grid.count_trees(dx, dy)
        for dx, dy in ROUTES
    ]

    print(f"Part B: {' x '.join(map(str, answers))} = {prod(answers)}")


if __name__ == "__main__":
    main()

### EOF ###