# Advent of Code - 2021 - Day 06
# Lanternfish

from pathlib import Path
from collections import Counter

# Constants and type aliases

DAYS_A = 80
DAYS_B = 256

RESET_TIMER = 6
NEW_FISH_TIMER = 8

type Population = list[int]


def parse_input(data: str) -> Population:
    """Parse the initial lanternfish population."""
    data = data.strip()

    if not data:
        return []

    return [int(value) for value in data.split(",")]


def load_input() -> Population:
    """Load the lanternfish population from the puzzle directory."""
    return parse_input(Path(__file__).with_name("input.txt").read_text())


# Part A

def step_A(population: Population) -> Population:
    """Simulate one day of lanternfish reproduction."""
    output: Population = []
    new_fish = 0
    for fish in population:
        if fish == 0:
            output.append(RESET_TIMER)
            new_fish += 1
        else:
            output.append(fish - 1)

    output.extend([NEW_FISH_TIMER] * new_fish)
    return output


def simulate_A(population: Population, days: int) -> int:
    """Simulate the population for a specified number of days."""
    fishtank = population

    for _ in range(days):
        fishtank = step_A(fishtank)

    return len(fishtank)


def solve_A(population: Population) -> int:
    """Calculate the lanternfish population after 80 days."""
    return simulate_A(population, DAYS_A)


# Part B

def step_B1(fishtank: Counter[int]) -> Counter[int]:
    """Calculate the next day's population frequencies."""
    next_gen: Counter[int] = Counter()
    new_fish: int = 0

    for generation, qty in fishtank.items():
        if generation == 0:
            new_fish = qty
            next_gen[NEW_FISH_TIMER] = qty
        else:
            next_gen[generation - 1] = qty

    next_gen[RESET_TIMER] += new_fish
    return next_gen

def step_B(fishtank: Counter[int]) -> Counter[int]:
    """Calculate the next day's population frequencies."""
    next_gen: Counter[int] = Counter()

    for timer, qty in fishtank.items():
        if timer == 0:
            next_gen[RESET_TIMER] += qty
            next_gen[NEW_FISH_TIMER] += qty
        else:
            next_gen[timer - 1] += qty

    return next_gen

def simulate_B(population: Population, days: int) -> int:
    """Simulate the population according to Part B requirements."""
    # Very Bad! 201.05 GiB of RAM
    # Don't return simulate_A(population, days)
    
    fishtank: Counter[int] = Counter(population)

    for _ in range(days):
        fishtank = step_B(fishtank)

    # Return the counters
    return fishtank.total()
    return sum(fishtank.values())


def solve_B(population: Population) -> int:
    """Calculate the lanternfish population after 256 days."""
    return simulate_B(population, DAYS_B)


# Testing

TEST_DATA = "3,4,3,1,2"


def run_tests_parser() -> None:
    """Test parsing of lanternfish timer values."""
    assert parse_input(TEST_DATA) == [3, 4, 3, 1, 2]

    # Synthetic examples
    assert parse_input("") == []
    assert parse_input("0") == [0]
    assert parse_input("8") == [8]
    assert parse_input("0,1,2,3,4,5,6,7,8") == list(range(9))
    assert parse_input(" 3,4,3,1,2\n") == [3, 4, 3, 1, 2]
    assert parse_input("1, 2, 3") == [1, 2, 3]

    print("Parser tests passed.")


def run_tests_step() -> None:
    """Test individual days of lanternfish reproduction."""
    step = step_A
    # Empty population
    assert step([]) == []

    # Ordinary timer decrements
    assert step([1]) == [0]
    assert step([8]) == [7]
    assert step([3, 4, 5]) == [2, 3, 4]

    # Single reproduction
    assert step([0]) == [6, 8]

    # Multiple reproductions
    assert sorted(step([0, 0])) == [6, 6, 8, 8]

    # Mixed population
    assert sorted(step([0, 1, 2])) == [0, 1, 6, 8]

    # Official example: first three days
    population = parse_input(TEST_DATA)

    population = step(population)
    assert sorted(population) == sorted([2, 3, 2, 0, 1])

    population = step(population)
    assert sorted(population) == sorted([1, 2, 1, 6, 0, 8])

    population = step(population)
    assert sorted(population) == sorted([0, 1, 0, 5, 6, 7, 8])

    # Input immutability
    original = [0, 1, 2]
    step(original)
    assert original == [0, 1, 2]

    print("Daily simulation tests passed.")


def run_tests_simulate_A() -> None:
    """Test population simulation over multiple days."""
    population = parse_input(TEST_DATA)

    # Official example
    assert simulate_A(population, 0) == 5
    assert simulate_A(population, 1) == 5
    assert simulate_A(population, 2) == 6
    assert simulate_A(population, 3) == 7
    assert simulate_A(population, 18) == 26
    assert simulate_A(population, 80) == 5934

    # Empty population
    assert simulate_A([], 0) == 0
    assert simulate_A([], 10) == 0

    # Single fish
    assert simulate_A([0], 0) == 1
    assert simulate_A([0], 1) == 2
    assert simulate_A([0], 7) == 2
    assert simulate_A([0], 8) == 3

    # Newborn fish
    assert simulate_A([8], 8) == 1
    assert simulate_A([8], 9) == 2

    # Input immutability
    assert population == parse_input(TEST_DATA)

    print("Part A simulation tests passed.")


def run_tests_A() -> None:
    """Test Part A against the official example."""
    population = parse_input(TEST_DATA)

    assert solve_A(population) == 5934
    assert solve_A([]) == 0

    # Input immutability
    assert population == parse_input(TEST_DATA)

    print("Part A tests passed.")


def run_tests_simulate_B() -> None:
    """Test Part B simulation over multiple days."""
    population = parse_input(TEST_DATA)

    # Official examples
    assert simulate_B(population, 0) == 5
    assert simulate_B(population, 18) == 26
    assert simulate_B(population, 80) == 5934
    assert simulate_B(population, 256) == 26984457539

    # Empty population
    assert simulate_B([], 256) == 0

    # Single fish
    assert simulate_B([0], 1) == 2
    assert simulate_B([0], 7) == 2
    assert simulate_B([0], 8) == 3

    # Compare both implementations over smaller simulations
    for days in range(19):
        assert simulate_B(population, days) == simulate_A(
            population, days
        )

    # Input immutability
    assert population == parse_input(TEST_DATA)

    print("Part B simulation tests passed.")


def run_tests_B() -> None:
    """Test Part B against the official example."""
    population = parse_input(TEST_DATA)

    assert solve_B(population) == 26984457539
    assert solve_B([]) == 0

    # Input immutability
    assert population == parse_input(TEST_DATA)

    print("Part B tests passed.")


def main() -> None:
    print("Advent of Code 2021-06")

    population = load_input()

    print(f"Loaded {len(population)} lanternfish.")

    run_tests_parser()

    run_tests_step()
    run_tests_simulate_A()

    run_tests_A()
    reportA = solve_A(population)
    print(f"Part A: {reportA}")

    run_tests_simulate_B()
    run_tests_B()
    reportB = solve_B(population)
    print(f"Part B: {reportB}")


if __name__ == "__main__":
    main()

### EOF ###