
# Advent of Code - 2020 - Day 17
# Conway Cubes

from pathlib import Path

# Constants and type aliases

ACTIVE = "#"
INACTIVE = "."
TARGET_CYCLES_A = 6

Coordinate = tuple[int, int, int]
Grid = list[str]

TEST_DATA = """\
.#.
..#
###
"""


def parse_input(data: str) -> Grid:
    """Parse the initial two-dimensional slice."""
    return data.strip().splitlines()


def load_input() -> Grid:
    """Load the initial slice from the puzzle directory."""
    return parse_input(
        Path(__file__).with_name("input.txt").read_text()
    )


# Part A

class ConwayCubes:
    """Simulate a three-dimensional Conway cube system."""

    def __init__(self, grid: Grid) -> None:
        """Initialize the pocket dimension from a slice at z=0."""
        self._active: set[Coordinate] = set()
        self._generation: int = 0

        for y, row in enumerate(grid):
            for x, cell in enumerate(row):
                if cell == ACTIVE:
                    self._active.add((x, y, 0))

    @property
    def generation(self) -> int:
        """Return the number of completed cycles."""
        return self._generation

    def is_active(self, coordinate: Coordinate) -> bool:
        """Determine whether a cube is active."""
        return coordinate in self._active

    def count_active(self) -> int:
        """Return the total number of active cubes."""
        return len(self._active)

    def get_neighbors(
        self, coordinate: Coordinate
    ) -> set[Coordinate]:
        """Return the 26 neighboring cube coordinates."""
        raise NotImplementedError

    def count_active_neighbors(
        self, coordinate: Coordinate
    ) -> int:
        """Count the active neighbors of a cube."""
        raise NotImplementedError

    def get_next_state(self, coordinate: Coordinate) -> bool:
        """Determine whether a cube will be active next cycle."""
        raise NotImplementedError

    def get_candidates(self) -> set[Coordinate]:
        """Identify cubes that need evaluation this cycle."""
        raise NotImplementedError

    def step(self) -> None:
        """Advance the simulation by one complete cycle."""
        raise NotImplementedError

    def run(self, cycles: int) -> int:
        """Advance the requested cycles and return the active count."""
        raise NotImplementedError


def solve_A(data: Grid) -> int:
    """Solve Part A."""
    return ConwayCubes(data).run(TARGET_CYCLES_A)


# Testing

def run_tests_parser() -> None:
    """Test input parsing."""
    assert parse_input(TEST_DATA) == [".#.", "..#", "###"]
    assert parse_input("#\n") == ["#"]
    assert parse_input("##.\n..#\n") == ["##.", "..#"]

    print("Parser tests passed.")


def run_tests_initialization() -> None:
    """Test initial cube placement and state."""
    game = ConwayCubes(parse_input(TEST_DATA))

    assert game.generation == 0
    assert game.count_active() == 5

    assert game.is_active((1, 0, 0))
    assert game.is_active((2, 1, 0))
    assert game.is_active((0, 2, 0))
    assert game.is_active((1, 2, 0))
    assert game.is_active((2, 2, 0))

    assert not game.is_active((0, 0, 0))
    assert not game.is_active((1, 0, 1))
    assert not game.is_active((1, 0, -1))
    assert not game.is_active((100, 100, 100))

    assert ConwayCubes(["..."]).count_active() == 0
    assert ConwayCubes(["#"]).count_active() == 1

    print("Initialization tests passed.")


def run_tests_neighbors() -> None:
    """Test neighboring coordinates and active counts."""
    game = ConwayCubes(parse_input(TEST_DATA))

    neighbors = game.get_neighbors((0, 0, 0))

    assert len(neighbors) == 26
    assert (0, 0, 0) not in neighbors
    assert (1, 1, 1) in neighbors
    assert (-1, -1, -1) in neighbors
    assert (0, 0, -1) in neighbors
    assert (2, 0, 0) not in neighbors

    # Neighbors must work away from the origin.
    neighbors = game.get_neighbors((5, -3, 2))

    assert len(neighbors) == 26
    assert (5, -3, 2) not in neighbors
    assert (6, -2, 3) in neighbors
    assert (4, -4, 1) in neighbors

    # Active neighbor counts.
    assert game.count_active_neighbors((0, 0, 0)) == 1
    assert game.count_active_neighbors((1, 1, 0)) == 5
    assert game.count_active_neighbors((1, 1, 1)) == 5
    assert game.count_active_neighbors((1, 1, 2)) == 0

    print("Neighbor tests passed.")


def run_tests_rules() -> None:
    """Test the cube transition rules independently."""

    # Active cube with zero neighbors becomes inactive.
    game = ConwayCubes(["#"])
    assert not game.get_next_state((0, 0, 0))

    # Active cube with two neighbors survives.
    game = ConwayCubes(["###"])
    assert game.get_next_state((1, 0, 0))

    # Active cube with three neighbors survives.
    game = ConwayCubes(["##", "##"])
    assert game.get_next_state((0, 0, 0))

    # Active cube with too many neighbors becomes inactive.
    game = ConwayCubes(["###", "###", "###"])
    assert not game.get_next_state((1, 1, 0))

    # Inactive cube with exactly three neighbors becomes active.
    game = ConwayCubes(["###"])
    assert game.get_next_state((1, 1, 0))

    # Inactive cube with two neighbors remains inactive.
    game = ConwayCubes(["##"])
    assert not game.get_next_state((0, 1, 0))

    # Inactive cube with four neighbors remains inactive.
    game = ConwayCubes(["##", "##"])
    assert not game.get_next_state((0, 0, 1))

    print("Transition rule tests passed.")


def run_tests_A() -> None:
    """Test Part A against official examples and edge cases."""
    game = ConwayCubes(parse_input(TEST_DATA))

    # Official example: active counts after the first three cycles.
    game.step()
    assert game.generation == 1
    assert game.count_active() == 11

    game.step()
    assert game.generation == 2
    assert game.count_active() == 21

    game.step()
    assert game.generation == 3
    assert game.count_active() == 38

    # Official Part A answer.
    assert solve_A(parse_input(TEST_DATA)) == 112

    # Synthetic edge cases.
    assert ConwayCubes(["#"]).run(0) == 1
    assert ConwayCubes(["#"]).run(1) == 0
    assert ConwayCubes(["#"]).run(6) == 0
    assert ConwayCubes(["..."]).run(6) == 0

    # Verify that run() advances additional cycles.
    game = ConwayCubes(parse_input(TEST_DATA))
    game.run(3)
    assert game.run(3) == 112
    assert game.generation == 6

    # Input immutability.
    grid = parse_input(TEST_DATA)
    ConwayCubes(grid).run(6)
    assert grid == parse_input(TEST_DATA)

    print("Part A tests passed.")


def main() -> None:
    print("Advent of Code 2020-D17")

    data = load_input()
    print(f"Loaded initial slice: {len(data[0])} x {len(data)}")

    run_tests_parser()
    run_tests_initialization()

    # Part A
    # run_tests_neighbors()
    # run_tests_rules()
    # run_tests_A()

    # reportA = solve_A(data)
    # print(f"Part A: {reportA}")


if __name__ == "__main__":
    main()

### EOF ###