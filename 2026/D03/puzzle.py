# Advent of Code 2026 - Day 3

from pathlib import Path

def read_input(file_path):
    with open(file_path, 'r') as f:
        return [line.strip() for line in f.readlines()]


class TreeGrid:
    def __init__(self, grid_text: str) -> None:
        self.grid: list[list[str]] = [
            list(line) for line in grid_text.strip().splitlines()
        ]

        self._height: int = len(self.grid)
        self._width: int = len(self.grid[0]) if self._height else 0

        # Validate that the grid is rectangular
        if any(len(row) != self._width for row in self.grid):
            raise ValueError("Grid must be rectangular")

        # Convert grid to binary
        self.binary_grid: list[list[int]] = [
            [1 if cell == "#" else 0 for cell in row]
            for row in self.grid
        ]

    def height(self) -> int:
        return self._height

    def width(self) -> int:
        return self._width

    def count_horizontal_squares(self) -> int:
        """Count horizontal squares with trees at all four vertices."""
        # Part A solution
        count = 0
        x, y = 0, 0
        for y in range(self._height - 1):
            for x in range(self._width - 1):
                if self.binary_grid[y][x] == 1:
                    # Check if the square has trees at all four vertices
                    for size in range(1, min(self._width - x, self._height - y)):
                        if (self.binary_grid[y][x + size] == 1 and
                                self.binary_grid[y + size][x] == 1 and
                                self.binary_grid[y + size][x + size] == 1):

                            count += 1
        return count
        for row in self.binary_grid:
            for cell in row[:-1]:
                # Find the right edge to determine the width of the square
                if cell == 1:
                    # Check if the square has trees at all four vertices
                    if (row.index(cell) + 3 < self._width and
                            self.binary_grid[row.index(cell) + 1][self.binary_grid[row.index(cell)].index(cell)] == 1 and
                            self.binary_grid[row.index(cell) + 1][self.binary_grid[row.index(cell)].index(cell) + 3] == 1 and
                            self.binary_grid[row.index(cell)][self.binary_grid[row.index(cell)].index(cell) + 3] == 1):
                        count += 1
        return count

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



if __name__ == "__main__":
    print("Advent of Code 2026 - Day 3")
    run_tests_A()
    input_data = read_input(Path(__file__).parent / "input.txt")
    field = TreeGrid("\n".join(input_data))
    print(f"Loaded input grid: {field.height()}x{field.width()}")

    # Part A
    print(f"Part A: Total squares found: {field.count_horizontal_squares()}")

    # Part B