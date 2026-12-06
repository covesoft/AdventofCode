
# Advent of Code - 2020 - Day 11

from pathlib import Path

FLOOR = "."
EMPTY = "L"
OCCUPIED = "#"

OCCUPANCY_THRESHOLD_A = 4
OCCUPANCY_THRESHOLD_B = 5

DIRECTIONS: tuple[tuple[int, int], ...] = (
    (-1, -1), (0, -1), (1, -1),
    (-1,  0),          (1,  0),
    (-1,  1), (0,  1), (1,  1),
)

Grid = list[str]


def parse_layout(data: str) -> Grid:
    """Parse a seating layout into rows of characters."""
    return data.strip().splitlines()


def load_input() -> Grid:
    """Load the ferry seating layout from the input file."""
    data = Path(__file__).with_name("input.txt").read_text()
    return parse_layout(data)


class SeatingSystem:
    """Simulate the ferry's seating system."""

    def __init__(self, layout: Grid) -> None:
        self._initial_layout = layout.copy()
        self.reset()

    def reset(self) -> None:
        """Restore the original seating layout."""
        self._grid = self._initial_layout.copy()
        self._generation = 0

    @property
    def width(self) -> int:
        return len(self._grid[0]) if self._grid else 0

    @property
    def height(self) -> int:
        return len(self._grid)

    @property
    def generation(self) -> int:
        return self._generation

    @property
    def grid(self) -> Grid:
        return self._grid.copy()

    def __str__(self) -> str:
        """Return a printable representation of the layout."""
        return "\n".join(self._grid)

    def in_bounds(self, x: int, y: int) -> bool:
        """Determine whether coordinates are within the grid."""
        return 0 <= x < self.width and 0 <= y < self.height

    def get_cell(self, x: int, y: int) -> str:
        """Return the character at the given coordinates."""
        if not self.in_bounds(x, y):
            raise IndexError(f"Invalid coordinates: ({x}, {y})")

        return self._grid[y][x]

    def count_occupied(self) -> int:
        """Count all occupied seats in the current layout."""
        return sum(row.count(OCCUPIED) for row in self._grid)

    # Part A

    def count_adjacent_occupied(self, x: int, y: int) -> int:
        """Count occupied seats immediately adjacent to a cell."""
        valid_count = 0

        for dx, dy in DIRECTIONS:
            nx, ny = x + dx, y + dy

            if not self.in_bounds(nx, ny):
                continue

            if self.get_cell(nx, ny) == OCCUPIED:
                valid_count += 1

        return valid_count
        # or
        return sum(
            self.get_cell(x + dx, y + dy) == OCCUPIED
            for dx, dy in DIRECTIONS
            if self.in_bounds(x + dx, y + dy)
        )


    def get_next_cell_A(self, x: int, y: int) -> str:
        """Determine a cell's next state under Part A rules.

        Empty seats become occupied if no neighbors are occupied.
        Occupied seats become empty if four or more neighbors
        are occupied. Otherwise, the cell remains unchanged.
        """
        cell = self.get_cell(x, y)

        if cell == FLOOR:
            return FLOOR

        neighbors = self.count_adjacent_occupied(x, y)

        if cell == EMPTY and neighbors == 0:
            return OCCUPIED

        if cell == OCCUPIED and neighbors >= OCCUPANCY_THRESHOLD_A:
            return EMPTY

        return cell


    def step_A1(self) -> bool:
        """Advance one generation under Part A rules.

        Return True if the layout changed, otherwise False.
        """
        soon: Grid = []

        for y in range(self.height):
            new_row: list[str] = []

            for x in range(self.width):
                new_cell = self.get_next_cell_A(x, y)
                new_row.append(new_cell)

            soon.append("".join(new_row))

        changed = soon != self._grid

        self._grid = soon
        self._generation += 1

        return changed


    def step_A(self) -> bool:
        """Advance one generation under Part A rules.

        Return True if the layout changed, otherwise False.
        """
        soon: Grid = [
            "".join(
                self.get_next_cell_A(x, y)
                for x in range(self.width)
            )
            for y in range(self.height)
        ]

        changed = soon != self._grid

        self._grid = soon
        self._generation += 1

        return changed

    def run_A(self) -> int:
        """Simulate until stable and return occupied seat count."""
        # Amazingly this is it
        while self.step_A():
            pass

        seats_filled = self.count_occupied()

        if False: print(
            f"After {self.generation} cycles, "
            f"{seats_filled} seats were used."
        )

        return seats_filled




    # Part B

    def count_linear_occupied1(self, x: int, y: int) -> int:
        """Look until you find a blocking object in all 8 directions"""
        valid_count = 0

        def seek_chair(dx: int, dy: int) -> bool: #(int, int):
            found = False
            relx, rely = 0, 0
            while not found:
                relx, rely = relx + dx, rely + dy
                if not self.in_bounds(relx + x, rely + y):
                    return False
                cell = self.get_cell(relx + x, rely + y)
                if cell == OCCUPIED:
                    found = True
                    return found
                elif cell == EMPTY:
                    return False
                elif cell == FLOOR:
                    continue


        for dx, dy in DIRECTIONS:
            # Seek in each direction for a chair
            if seek_chair(dx=dx, dy=dy):
                valid_count += 1

        return valid_count


    def count_linear_occupied(self, x: int, y: int) -> int:
        """Count visible occupied seats in all eight directions."""

        def seek_chair(dx: int, dy: int) -> bool:
            nx, ny = x + dx, y + dy

            while self.in_bounds(nx, ny):
                cell = self.get_cell(nx, ny)

                if cell == OCCUPIED:
                    return True

                if cell == EMPTY:
                    return False

                nx += dx
                ny += dy

            return False

        return sum(
            seek_chair(dx, dy)
            for dx, dy in DIRECTIONS
        )

    def get_next_cell_B(self, x: int, y: int) -> str:
        """Determine a cell's next state under Part B rules."""
        cell = self.get_cell(x, y)

        if cell == FLOOR:
            return FLOOR

        neighbors = self.count_linear_occupied(x, y)

        if cell == EMPTY and neighbors == 0:
            return OCCUPIED

        if cell == OCCUPIED and neighbors >= OCCUPANCY_THRESHOLD_B:
            return EMPTY

        return cell

    def step_B(self) -> bool:
        """Advance one generation under Part B rules."""
        soon: Grid = [
            "".join(
                self.get_next_cell_B(x, y)
                for x in range(self.width)
            )
            for y in range(self.height)
        ]

        changed = bool(soon != self._grid)

        self._grid = soon
        self._generation += 1

        return changed

    def run_B(self) -> int:
        """Simulate until stable and return occupied seat count."""

        while self.step_B():
            pass

        return self.count_occupied()


# Part A

def count_stable_occupied_A(layout: Grid) -> int:
    """Return the occupied seat count after stabilization."""
    system = SeatingSystem(layout)
    return system.run_A()


# Part B

def count_stable_occupied_B(layout: Grid) -> int:
    """Return the occupied seat count under Part B rules."""
    system = SeatingSystem(layout)
    return system.run_B()


# Testing

TEST_DATA = """L.LL.LL.LL
LLLLLLL.LL
L.L.L..L..
LLLL.LL.LL
L.LL.LL.LL
L.LLLLL.LL
..L.L.....
LLLLLLLLLL
L.LLLLLL.L
L.LLLLL.LL"""

TEST_GENERATION_1_A = """#.##.##.##
#######.##
#.#.#..#..
####.##.##
#.##.##.##
#.#####.##
..#.#.....
##########
#.######.#
#.#####.##"""

TEST_GENERATION_2_A = """#.LL.L#.##
#LLLLLL.L#
L.L.L..L..
#LLL.LL.L#
#.LL.LL.LL
#.LLLL#.##
..L.L.....
#LLLLLLLL#
#.LLLLLL.L
#.#LLLL.##"""

TEST_STABLE_A = """#.#L.L#.##
#LLL#LL.L#
L.#.L..#..
#L##.##.L#
#.#L.LL.LL
#.#L#L#.##
..L.L.....
#L#L##L#L#
#.LLLLLL.L
#.#L#L#.##"""


def run_tests_parser() -> None:
    """Test layout parsing."""
    layout = parse_layout(TEST_DATA)

    assert len(layout) == 10
    assert all(len(row) == 10 for row in layout)
    assert layout[0] == "L.LL.LL.LL"

    assert parse_layout("L.L\n###\n") == ["L.L", "###"]
    assert parse_layout("L") == ["L"]
    assert parse_layout("") == []

    print("Parser tests passed!")


def run_tests_system() -> None:
    """Test basic seating system functionality."""
    layout = parse_layout(TEST_DATA)
    system = SeatingSystem(layout)

    assert system.width == 10
    assert system.height == 10
    assert system.generation == 0
    assert system.count_occupied() == 0

    # Coordinate tests
    assert system.in_bounds(0, 0)
    assert system.in_bounds(9, 9)
    assert not system.in_bounds(-1, 0)
    assert not system.in_bounds(0, -1)
    assert not system.in_bounds(10, 0)
    assert not system.in_bounds(0, 10)

    # Cell retrieval
    assert system.get_cell(0, 0) == EMPTY
    assert system.get_cell(1, 0) == FLOOR
    assert system.get_cell(2, 0) == EMPTY

    # Non-square grid to catch x/y transposition
    system = SeatingSystem([
        "L.#",
        "#LL",
    ])

    assert system.width == 3
    assert system.height == 2
    assert system.get_cell(2, 0) == OCCUPIED
    assert system.get_cell(0, 1) == OCCUPIED
    assert system.get_cell(2, 1) == EMPTY
    assert system.count_occupied() == 2

    # Printable representation
    assert str(system) == "L.#\n#LL"

    # Protect internal grid from external modification
    snapshot = system.grid
    snapshot[0] = "..."
    assert system.get_cell(0, 0) == EMPTY

    # Protect internal grid from input modification
    layout = ["L"]
    system = SeatingSystem(layout)
    layout[0] = "#"
    assert system.get_cell(0, 0) == EMPTY

    print("Seating system tests passed!")


def run_tests_adjacent() -> None:
    """Test adjacent occupied seat counting."""

    system = SeatingSystem([
        "###",
        "#L#",
        "###",
    ])

    # Center, corner, and edge
    assert system.count_adjacent_occupied(1, 1) == 8
    assert system.count_adjacent_occupied(0, 0) == 2
    assert system.count_adjacent_occupied(1, 0) == 4

    # Floors and empty seats do not count
    system = SeatingSystem([
        "#.L",
        ".L.",
        "L.#",
    ])

    assert system.count_adjacent_occupied(1, 1) == 2

    # A cell does not count itself
    system = SeatingSystem(["#"])
    assert system.count_adjacent_occupied(0, 0) == 0

    # No occupied neighbors
    system = SeatingSystem([
        "LLL",
        "LLL",
        "LLL",
    ])

    assert system.count_adjacent_occupied(1, 1) == 0

    print("Adjacent seat tests passed!")


def run_tests_rules_A() -> None:
    """Test individual cell transitions under Part A rules."""

    # Empty seat with no occupied neighbors becomes occupied
    system = SeatingSystem(["L"])
    assert system.get_next_cell_A(0, 0) == OCCUPIED

    # Empty seat with an occupied neighbor stays empty
    system = SeatingSystem(["L#"])
    assert system.get_next_cell_A(0, 0) == EMPTY

    # Occupied seat with no neighbors stays occupied
    system = SeatingSystem(["#"])
    assert system.get_next_cell_A(0, 0) == OCCUPIED

    # Occupied seat with exactly three occupied neighbors
    system = SeatingSystem([
        "###",
        ".#.",
        "...",
    ])

    assert system.get_next_cell_A(1, 1) == OCCUPIED

    # Occupied seat with exactly four occupied neighbors
    system = SeatingSystem([
        ".#.",
        "###",
        ".#.",
    ])

    assert system.get_next_cell_A(1, 1) == EMPTY

    # Floor never changes
    system = SeatingSystem([
        "###",
        "#.#",
        "###",
    ])

    assert system.get_next_cell_A(1, 1) == FLOOR

    print("Part A transition tests passed!")


def run_tests_step_A() -> None:
    """Test complete generations under Part A rules."""

    system = SeatingSystem(parse_layout(TEST_DATA))

    assert system.step_A()
    assert system.generation == 1
    assert system.grid == parse_layout(TEST_GENERATION_1_A)
    assert system.count_occupied() == 71

    assert system.step_A()
    assert system.generation == 2
    assert system.grid == parse_layout(TEST_GENERATION_2_A)
    assert system.count_occupied() == 20

    # Simultaneous updates
    system = SeatingSystem(["LL"])
    assert system.step_A()
    assert system.grid == ["##"]

    # Already stable
    system = SeatingSystem(["#"])
    assert not system.step_A()
    assert system.grid == ["#"]

    # Reset after simulation
    system = SeatingSystem(["LL"])
    system.step_A()
    system.reset()

    assert system.grid == ["LL"]
    assert system.generation == 0

    print("Part A generation tests passed!")


def run_tests_linear() -> None:
    """Test line-of-sight occupied seat counting."""

    # No neighbors (catches the infinite loop)
    system = SeatingSystem(["L"])
    assert system.count_linear_occupied(0, 0) == 0

    # Entirely floor beyond the origin
    system = SeatingSystem(["L...."])
    assert system.count_linear_occupied(0, 0) == 0

    # See through floor
    system = SeatingSystem(["L...#"])
    assert system.count_linear_occupied(0, 0) == 1

    # Empty seat blocks occupied seat
    system = SeatingSystem(["L.L.#"])
    assert system.count_linear_occupied(0, 0) == 0

    # Only count the first occupied seat
    system = SeatingSystem(["L.#.#"])
    assert system.count_linear_occupied(0, 0) == 1

    # Occupied seats in all eight directions
    system = SeatingSystem([
        "#.#.#",
        ".....",
        "#.L.#",
        ".....",
        "#.#.#",
    ])

    assert system.count_linear_occupied(2, 2) == 8

    # Official line-of-sight example
    system = SeatingSystem(parse_layout(""".......#.
...#.....
.#.......
.........
..#L....#
....#....
.........
#........
...#....."""))

    assert system.count_linear_occupied(3, 4) == 8

    print("Linear occupancy tests passed!")

def run_tests_A() -> None:
    """Test the complete Part A simulation."""

    run_tests_adjacent()
    run_tests_rules_A()
    run_tests_step_A()

    layout = parse_layout(TEST_DATA)
    original = layout.copy()

    system = SeatingSystem(layout)

    assert system.run_A() == 37
    assert system.grid == parse_layout(TEST_STABLE_A)

    # Another step must not change the stable layout
    assert not system.step_A()

    # Ensure the original layout was not modified
    assert layout == original

    # Small layouts
    assert count_stable_occupied_A(["L"]) == 1
    assert count_stable_occupied_A(["#"]) == 1
    assert count_stable_occupied_A(["."]) == 0
    assert count_stable_occupied_A(["LL"]) == 2
    assert count_stable_occupied_A([]) == 0

    print("All Part A tests passed!")


def run_tests_B() -> None:
    """Test Part B against the official example."""

    run_tests_linear()

    layout = parse_layout(TEST_DATA)

    assert count_stable_occupied_B(layout) == 26

    print("All Part B tests passed!")




def main() -> None:
    print("Advent of Code 2020-D11")

    layout = load_input()
    system = SeatingSystem(layout)

    print(f"Loaded {system.width} x {system.height} layout.")
    print(f"Total cells: {system.width * system.height:,}")
    print(f"Total seats: {sum(row.count(EMPTY) + row.count(OCCUPIED) for row in layout):,}")

    run_tests_parser()
    run_tests_system()

    # Part A
    run_tests_A()
    reportA = count_stable_occupied_A(layout)
    print(f"Occupied seats for part A: {reportA}")

    # Part B
    run_tests_B()
    reportB = count_stable_occupied_B(layout)
    print(f"Occupied seats for part B: {reportB}")


if __name__ == "__main__":
    main()

### EOF ###