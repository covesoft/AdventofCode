# Advent of Code 2026 - Day 3

from pathlib import Path

def read_input(file_path: Path) -> str:
    return file_path.read_text().strip()

class TreeGrid:
    def __init__(self, grid_text: str) -> None:
        lines = grid_text.strip().splitlines()

        self._height: int = len(lines)
        self._width: int = len(lines[0]) if lines else 0

        # Validate that the grid is rectangular
        if any(len(line) != self._width for line in lines):
            raise ValueError("Grid must be rectangular")

        # Validate grid data
        if any(cell not in "#." for line in lines for cell in line):
            raise ValueError("Grid contains invalid characters")

        # Convert grid to boolean cells
        self.grid: list[list[bool]] = [
            [cell == "#" for cell in line]
            for line in lines
        ]

    def height(self) -> int:
        return self._height

    def width(self) -> int:
        return self._width

    def count_horizontal_squares(self) -> int:
        """Count horizontal squares with trees at all four vertices."""
        # Part A solution
        count = 0

        for y in range(self._height - 1):
            for x in range(self._width - 1):
                if self.grid[y][x]:
                    # Found a tree, check for squares
                    for size in range(1, min(self._width - x,
                                             self._height - y)):
                        if (
                            self.grid[y][x + size]
                            and self.grid[y + size][x]
                            and self.grid[y + size][x + size]
                        ):
                            count += 1
        return count



    def count_all_squares(self) -> int:
        """Count squares at any rotation with trees at all four vertices."""
        # Part B solution
        def rotate_vector_90(dx: int, dy: int) -> tuple[int, int]:
            """Rotate a vector clockwise by 90 degrees in grid coordinates."""
            return (-dy, dx)
        def test_rotation():
            assert rotate_vector_90(4, 0) == (0, 4)
            assert rotate_vector_90(0, 4) == (-4, 0)
            assert rotate_vector_90(-4, 0) == (0, -4)
            assert rotate_vector_90(0, -4) == (4, 0)
            assert rotate_vector_90(3, 1) == (-1, 3)
            assert rotate_vector_90(1, -3) == (3, 1)
        test_rotation()
        def check_square():
            pass


def run_tests_A():
    test_cases = [
        # Maps containing one square
        ("""#...#
.....
.....
.....
#...#""", 1),

        (""".#..#
.....
.....
.#..#
.....""", 1),

        (""".....
.....
.##..
.##..
.....""", 1),

        ("""#.###
.##.#
##.##
.#.#.
.##.#""", 1),

        # Maps containing two squares
        ("""#..#
.##.
.##.
#..#""", 2),

        ("""#...#
.....
..#.#
.....
#.#.#""", 2),

        ("""#...#..
.......
..#...#
.......
#...#..
.......
..#...#""", 2),

        (""".##..
.##.#
.....
#.##.
..##.""", 2),

        # Map containing five squares
        ("""#.#.#
.....
#.#.#
.....
#.#.#""", 5),

        # Map containing thirty squares
        ("""#####
#####
#####
#####
#####""", 30),
    ]

    for i, (grid, expected) in enumerate(test_cases, start=1):
        result = TreeGrid(grid).count_horizontal_squares()
        assert result == expected, (
            f"Test {i} failed: expected {expected}, got {result}\n"
            f"{grid}"
        )

    print(f"All {len(test_cases)} Part A tests passed!")



def run_tests_B() -> None:
    test_cases: list[tuple[str, int]] = [
        # Maps containing one square
        ("""#...#
.....
.....
.....
#...#""", 1),

        (""".#...
....#
.....
#....
...#.""", 1),

        ("""..#..
.....
#...#
.....
..#..""", 1),

        ("""....#..
.......
#......
.......
......#
.......
..#....""", 1),

        # Maps containing six squares
        ("""#..#..#
.......
.......
#..#..#
.......
.......
#..#..#""", 6),

        ("""..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""", 6),

        # Map containing five squares
        ("""#.###
.##.#
##.##
.#.#.
.##.#""", 5),

        # Map containing 196 squares
        ("""#######
#######
#######
#######
#######
#######
#######""", 196),
    ]

    for i, (grid, expected) in enumerate(test_cases, start=1):
        result = TreeGrid(grid).count_all_squares()

        assert result == expected, (
            f"Test {i} failed: expected {expected}, got {result}\n"
            f"{grid}"
        )

    print(f"All {len(test_cases)} Part B tests passed!")


if __name__ == "__main__":
    print("Advent of Code 2026 - Day 3")
    run_tests_A()
    #run_tests_B()
    input_data = read_input(Path(__file__).parent / "input.txt")
    field = TreeGrid(input_data)
    print(f"Loaded input grid: {field.height()}x{field.width()}")

    # Part A
    print(f"Part A: Total (horizontal) squares found: {field.count_horizontal_squares()}")

    # Part B
    print(f"Part B: Total squares (incl. rotation) found: {field.count_all_squares()}")
### EOF ###