# Advent of Code - 2021 - Day 11

from pathlib import Path

Grid = list[list[int]]
Coordinate = tuple[int, int]

DIRECTIONS: tuple[Coordinate, ...] = (
    (-1, -1), (0, -1), (1, -1),
    (-1, 0),           (1, 0),
    (-1, 1),  (0, 1),  (1, 1),
)

PART_A_STEPS = 100
FLASH_THRESHOLD = 9 # Greater than this Flashes
FLASH_GROWTH = 1 # per step
FLASH_RADIANCE = 1 # diagonal increase
FLASH_RESET = 0

def parse_input(data: str) -> Grid:
    """Parse a rectangular grid of single-digit energy levels."""
    grid: Grid = []
    for line in data.strip().splitlines():
        if line.strip():
            grid.append([int(char) for char in line.strip()])
    if not grid or any(len(row) != len(grid[0]) for row in grid):
        raise ValueError('Expected a non-empty rectangular grid.')
    return grid


def load_input() -> Grid:
    """Load the energy grid from the puzzle directory."""
    return parse_input(Path(__file__).with_name('input.txt').read_text())


class OctopusGrid:
    """A stateful simulation of octopus energy levels."""

    def __init__(self, grid: Grid) -> None:
        self._grid: Grid = [row.copy() for row in grid]
        self._generation = 0
        self._total_flashes = 0

    @property
    def width(self) -> int:
        return len(self._grid[0])

    @property
    def height(self) -> int:
        return len(self._grid)

    @property
    def generation(self) -> int:
        return self._generation

    @property
    def total_flashes(self) -> int:
        return self._total_flashes

    def in_bounds(self, x: int, y: int) -> bool:
        """Return whether the coordinates are inside the grid."""
        return 0 <= x < self.width and 0 <= y < self.height

    def get_cell(self, x: int, y: int) -> int:
        """Return the energy level at a valid coordinate."""
        if not self.in_bounds(x, y):
            raise IndexError((x, y))
        return self._grid[y][x]

    def set_cell(self, x: int, y: int, energy: int) -> None:
        """Set the energy level at a valid coordinate."""
        if not self.in_bounds(x, y):
            raise IndexError((x, y))
        self._grid[y][x] = energy

    def get_neighbors(self, x: int, y: int) -> list[Coordinate]:
        """Return valid adjacent coordinates, including diagonals."""
        neighbors: list[Coordinate] = []
        for dx, dy in DIRECTIONS:
            nx, ny = x + dx, y + dy
            if self.in_bounds(nx, ny):
                neighbors.append((nx, ny))
        return neighbors

    def __str__(self) -> str:
        """Display energy levels, one row per line."""
        return '\n'.join(''.join(str(energy) for energy in row)
                         for row in self._grid)

    # Part A --------------------------------------------------------

    def step(self) -> int:
        """Advance one generation, update counters, and return new flashes."""
        flashed_cells: set[Coordinate] = set()

        # 1. Growth Phase - advance every cell
        for y in range(self.height):
            for x in range(self.width):
                self.set_cell(x, y, self.get_cell(x, y) + FLASH_GROWTH)

        # 2. Process Flashing Octopi
        for row_id in range(self.height):
            for col_id in range(self.width):
                cell = self.get_cell(col_id, row_id)
                if cell > FLASH_THRESHOLD: # 10 and above
                    flashed_cells.add((col_id, row_id))

        unhandled = flashed_cells.copy()

        while unhandled:
            x, y = unhandled.pop()
            # Increment the neighbors:
            for neighbor in self.get_neighbors(x,y):
                nx, ny = neighbor
                octopus = self.get_cell(nx,ny) + FLASH_RADIANCE
                self.set_cell(nx,ny, octopus)
                # Did they too flash?
                if octopus > FLASH_THRESHOLD and neighbor not in flashed_cells:
                    flashed_cells.add(neighbor)
                    unhandled.add(neighbor)


        # 3. Finally, set flashed octopi to zero
        for spent in flashed_cells:
            self.set_cell(*spent, FLASH_RESET)

        new_flashes = len(flashed_cells)

        # 4. Update state
        self._generation += 1 # one step complete
        self._total_flashes += new_flashes

        return new_flashes


    def run(self, steps: int) -> int:
        """Advance the requested number of steps and return flashes during them."""
        flashes: int = 0
        for turn in range(steps):
            flashes += self.step()
        return flashes


    # Part B --------------------------------------------------------
    def uniform_energy(self) -> int | None:
        """Return the common energy level if all cells agree."""
        energy = self.get_cell(0, 0)

        if all(cell == energy for row in self._grid for cell in row):
            return energy

        return None

    def is_synchronized(self) -> bool:
        """Return whether all octopuses are at their reset energy."""
        return all(
            cell == FLASH_RESET
            for row in self._grid
            for cell in row
        )


# Part A

def solve_A(data: Grid) -> int:
    """Return the total number of flashes after 100 steps."""
    octopi = OctopusGrid(data)
    octopi.run(PART_A_STEPS)
    return octopi.total_flashes

def solve_B(data: Grid) -> int: # What turn first has a simultaneous flash?
    """Return the turn number that (first) produces a full-grid flash."""
    octopi = OctopusGrid(data)
    MAX_LOOPS = 10_000

    while octopi.generation < MAX_LOOPS:
        octopi.step()
        if octopi.is_synchronized():
            #print(f"Synchronized after turn {octopi.generation}.")
            return octopi.generation #break
    return 0 # Failed



# Testing

SMALL_EXAMPLE = '''11111
19991
19191
19991
11111'''

SMALL_AFTER_1 = '''34543
40004
50005
40004
34543'''

SMALL_AFTER_2 = '''45654
51115
61116
51115
45654'''

TEST_DATA = '''5483143223
2745854711
5264556173
6141336146
6357385478
4167524645
2176841721
6882881134
4846848554
5283751526'''


def run_tests_parser() -> None:
    """Test parsing, coordinates, neighbors, and independent grid state."""
    data = parse_input('123\n456')
    assert data == [[1, 2, 3], [4, 5, 6]]
    grid = OctopusGrid(data)
    assert (grid.width, grid.height) == (3, 2)
    assert grid.get_cell(2, 1) == 6
    assert not grid.in_bounds(-1, 0)
    assert not grid.in_bounds(0, 2)
    assert set(grid.get_neighbors(0, 0)) == {(1, 0), (0, 1), (1, 1)}
    assert len(grid.get_neighbors(1, 0)) == 5
    assert len(OctopusGrid(parse_input(TEST_DATA)).get_neighbors(1, 1)) == 8
    assert str(grid) == '123\n456'
    grid.set_cell(0, 0, 9)
    assert grid.get_cell(0, 0) == 9
    assert data[0][0] == 1
    assert grid.generation == grid.total_flashes == 0
    print('Parser and grid tests passed.')


def run_tests_step() -> None:
    """Test individual generations against the small official example."""
    grid = OctopusGrid(parse_input(SMALL_EXAMPLE))
    assert grid.step() == 9
    assert str(grid) == SMALL_AFTER_1
    assert grid.generation == 1
    assert grid.total_flashes == 9
    assert grid.step() == 0
    assert str(grid) == SMALL_AFTER_2
    assert grid.generation == 2
    assert grid.total_flashes == 9
    print('Step tests passed.')


def run_tests_A() -> None:
    """Test multi-generation simulation and the official Part A answer."""
    data = parse_input(TEST_DATA)
    grid = OctopusGrid(data)
    assert grid.run(10) == 204
    assert grid.generation == 10
    assert grid.run(90) == 1452
    assert grid.total_flashes == 1656
    assert grid.generation == 100
    assert solve_A(data) == 1656
    assert data == parse_input(TEST_DATA)
    print('Part A tests passed.')


def run_tests_B() -> None:
    """Test the first synchronized flash against the official example."""
    data = parse_input(TEST_DATA)
    assert solve_B(data) == 195
    assert data == parse_input(TEST_DATA)
    print('Part B tests passed.')

def main() -> None:
    print('Advent of Code 2021-11')
    run_tests_parser()
    data = load_input()
    grid = OctopusGrid(data)
    print(f'Loaded a {grid.width} x {grid.height} grid of octopi.')
    del grid

    # Part A
    run_tests_step()
    run_tests_A()
    reportA = solve_A(data)
    print(f'Part A: {reportA}')

    # Part B
    run_tests_B()
    reportB = solve_B(data)
    print(f'Part B: {reportB}')

if __name__ == '__main__':
    main()

### EOF ###