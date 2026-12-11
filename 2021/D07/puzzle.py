# Advent of Code - 2021 - Day 07
# The Treachery of Whales

from pathlib import Path
from statistics import median_low

# Type aliases

type Position = int
type Fuel = int
type CrabFleet = list[Position]


def parse_input(data: str) -> CrabFleet:
    """Parse the initial horizontal positions of the crabs."""
    data = data.strip()

    if not data:
        return []

    return [int(value) for value in data.split(",")]


def load_input() -> CrabFleet:
    """Load the crab positions from the puzzle directory."""
    return parse_input(Path(__file__).with_name("input.txt").read_text())


# Part A

def fuel_cost_A1(crabs: CrabFleet, target: Position) -> Fuel:
    """Calculate the total fuel required to align at the target."""
    fuel_spent: Fuel = 0

    for crab in crabs:
        fuel_spent += abs(target - crab)

    return fuel_spent

def fuel_cost_A(crabs: CrabFleet, target: Position) -> Fuel:
    """Calculate the total fuel required to align at the target."""
    return sum(abs(target - crab) for crab in crabs)


def solve_A(crabs: CrabFleet) -> Fuel:
    """Find the minimum fuel required according to Part A rules."""
    return min(
        fuel_cost_A(crabs, target)
        for target in range(min(crabs), max(crabs) + 1)
    )

def solve_A2(crabs: CrabFleet) -> Fuel:
    """Find the minimum fuel using the median crab position."""
    return fuel_cost_A(crabs, median_low(crabs))


# Part B

def fuel_cost_B(crabs: CrabFleet, target: Position) -> Fuel:
    """Calculate the total fuel required according to Part B rules."""
    def fuel_for_crab(crab: Position, target: Position) -> Fuel:
        distance = abs(crab - target)
        # Map the fuel to the sum of each increasing step
        return distance * (distance + 1) // 2
    return sum(fuel_for_crab(crab, target) for crab in crabs)


def solve_B(crabs: CrabFleet) -> Fuel:
    """Find the minimum fuel required according to Part B rules."""
    return min(
        fuel_cost_B(crabs, target)
        for target in range(min(crabs), max(crabs) + 1)
    )

def solve_B2(crabs: CrabFleet) -> Fuel:
    """Find the minimum fuel using the mean crab position."""
    target, _ = divmod(sum(crabs), len(crabs))

    return min(
        fuel_cost_B(crabs, target),
        fuel_cost_B(crabs, target + 1),
    )


# Testing

TEST_DATA = "16,1,2,0,4,2,7,1,2,14"


def run_tests_parser() -> None:
    """Test parsing of crab positions."""
    assert parse_input(TEST_DATA) == [
        16, 1, 2, 0, 4, 2, 7, 1, 2, 14
    ]

    # Synthetic examples
    assert parse_input("") == []
    assert parse_input("0") == [0]
    assert parse_input("5,5,5") == [5, 5, 5]
    assert parse_input("1, 2, 3") == [1, 2, 3]
    assert parse_input(" 1,2,3\n") == [1, 2, 3]

    print("Parser tests passed.")


def run_tests_fuel_cost_A() -> None:
    """Test fuel calculations for individual target positions."""
    crabs = parse_input(TEST_DATA)

    # Official examples
    assert fuel_cost_A(crabs, 2) == 37
    assert fuel_cost_A(crabs, 1) == 41
    assert fuel_cost_A(crabs, 3) == 39
    assert fuel_cost_A(crabs, 10) == 71

    # Empty fleet
    assert fuel_cost_A([], 0) == 0

    # Single crab
    assert fuel_cost_A([5], 5) == 0
    assert fuel_cost_A([5], 2) == 3
    assert fuel_cost_A([5], 8) == 3

    # Multiple crabs
    assert fuel_cost_A([2, 2, 2], 2) == 0
    assert fuel_cost_A([2, 2, 2], 4) == 6
    assert fuel_cost_A([0, 4], 2) == 4
    assert fuel_cost_A([0, 2, 4], 2) == 4

    # Input immutability
    assert crabs == parse_input(TEST_DATA)

    print("Part A fuel cost tests passed.")


def run_tests_A() -> None:
    """Test minimum fuel requirements according to Part A rules."""
    crabs = parse_input(TEST_DATA)

    # Official example
    assert solve_A(crabs) == 37

    # Synthetic examples
    assert solve_A([0]) == 0
    assert solve_A([5]) == 0
    assert solve_A([3, 3, 3]) == 0
    assert solve_A([0, 4]) == 4
    assert solve_A([0, 2, 4]) == 4
    assert solve_A([1, 1, 10]) == 9
    assert solve_A([10, 1, 1]) == 9

    # Input immutability
    assert crabs == parse_input(TEST_DATA)

    print("Part A tests passed.")


def run_tests_fuel_cost_B() -> None:
    """Test fuel calculations according to Part B rules."""
    crabs = parse_input(TEST_DATA)

    # Official examples
    assert fuel_cost_B(crabs, 5) == 168
    assert fuel_cost_B(crabs, 2) == 206

    # Empty fleet
    assert fuel_cost_B([], 0) == 0

    # Single crab
    assert fuel_cost_B([5], 5) == 0
    assert fuel_cost_B([5], 4) == 1
    assert fuel_cost_B([5], 3) == 3
    assert fuel_cost_B([5], 2) == 6
    assert fuel_cost_B([5], 8) == 6

    # Multiple crabs
    assert fuel_cost_B([2, 2, 2], 2) == 0
    assert fuel_cost_B([2, 2, 2], 4) == 9
    assert fuel_cost_B([0, 4], 2) == 6
    assert fuel_cost_B([0, 2, 4], 2) == 6

    # Input immutability
    assert crabs == parse_input(TEST_DATA)

    print("Part B fuel cost tests passed.")


def run_tests_B() -> None:
    """Test minimum fuel requirements according to Part B rules."""
    crabs = parse_input(TEST_DATA)

    # Official example
    assert solve_B(crabs) == 168

    # Synthetic examples
    assert solve_B([0]) == 0
    assert solve_B([5]) == 0
    assert solve_B([3, 3, 3]) == 0
    assert solve_B([0, 4]) == 6
    assert solve_B([0, 2, 4]) == 6
    assert solve_B([0, 1]) == 1

    # Input immutability
    assert crabs == parse_input(TEST_DATA)

    print("Part B tests passed.")


def main() -> None:
    print("Advent of Code 2021-07")

    crabs = load_input()

    print(f"Loaded {len(crabs)} crab positions.")

    run_tests_parser()

    run_tests_fuel_cost_A()
    run_tests_A()
    reportA = solve_A(crabs)
    print(f"Part A: {reportA}")

    run_tests_fuel_cost_B()
    run_tests_B()
    reportB = solve_B(crabs)
    print(f"Part B: {reportB}")


if __name__ == "__main__":
    main()

### EOF ###