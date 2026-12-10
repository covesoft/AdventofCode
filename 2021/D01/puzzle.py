# Advent of Code - 2021 - Day 01
# Sonar Sweep

from pathlib import Path
from itertools import pairwise, islice

try:
    from more_itertools import sliding_window
except ModuleNotFoundError:
    sliding_window = None
    print("You don't have `more_itertools` installed.")


def parse_input(data: str) -> list[int]:
    """Parse the depth measurements."""
    return [int(line) for line in data.strip().splitlines()]


def load_input() -> list[int]:
    """Load depth measurements from the puzzle directory."""
    return parse_input(Path(__file__).with_name("input.txt").read_text())


# Part A

def solve_A(data: list[int]) -> int:
    """Count depth increases using an explicit iterator."""
    increases = 0
    measurements = iter(data)
    previous = next(measurements, None)

    if previous is None:
        return 0

    for current in measurements:
        if current > previous:
            increases += 1
        previous = current

    return increases


def solve_A_zip(data: list[int]) -> int:
    """Count depth increases using paired measurements."""
    return sum(
        1 for previous, current in zip(data, data[1:])
        if current > previous
    )


def solve_A_pairwise(data: list[int]) -> int:
    """Count depth increases using itertools.pairwise."""
    return sum(
        current > previous
        for previous, current in pairwise(data)
    )


# Part B

WINDOW_SIZE = 3


def solve_B(data: list[int]) -> int:
    """Count sliding window increases using islice."""
    triplets = zip(
        data,
        islice(data, 1, None),
        islice(data, 2, None),
    )
    window_sums = map(sum, triplets)

    return sum(
        current > previous
        for previous, current in pairwise(window_sums)
    )


def solve_B_sliding_window(data: list[int]) -> int:
    """Count sliding window increases using more_itertools."""
    if sliding_window is None:
        raise ImportError("more_itertools is not installed.")

    triplets = sliding_window(data, WINDOW_SIZE)
    window_sums = map(sum, triplets)

    return sum(
        current > previous
        for previous, current in pairwise(window_sums)
    )


def solve_B_optimized(data: list[int]) -> int:
    """Count increases by comparing entering and leaving values."""
    return sum(
        entering > leaving
        for leaving, entering in zip(
            data, islice(data, WINDOW_SIZE, None)
        )
    )


# Testing

TEST_DATA = """\
199
200
208
210
200
207
240
269
260
263
"""


def run_tests_A() -> None:
    """Test all Part A implementations."""
    data = parse_input(TEST_DATA)

    assert len(data) == 10
    assert data[0] == 199
    assert data[-1] == 263
    assert parse_input("") == []

    for solve in (solve_A, solve_A_zip, solve_A_pairwise):
        # Official example
        assert solve(data) == 7

        # Synthetic edge cases
        assert solve([]) == 0
        assert solve([100]) == 0
        assert solve([100, 101]) == 1
        assert solve([101, 100]) == 0
        assert solve([100, 100]) == 0
        assert solve([1, 2, 3, 4]) == 3
        assert solve([4, 3, 2, 1]) == 0
        assert solve([1, 3, 2, 4]) == 2

    print("Part A tests passed.")


def run_tests_B() -> None:
    """Test all available Part B implementations."""
    data = parse_input(TEST_DATA)

    solvers = [solve_B, solve_B_optimized]

    if sliding_window is not None:
        solvers.append(solve_B_sliding_window)

    for solve in solvers:
        # Official example
        assert solve(data) == 5

        # Synthetic edge cases
        assert solve([]) == 0
        assert solve([1]) == 0
        assert solve([1, 2]) == 0
        assert solve([1, 2, 3]) == 0
        assert solve([1, 2, 3, 4]) == 1
        assert solve([1, 2, 3, 4, 5]) == 2
        assert solve([5, 4, 3, 2, 1]) == 0
        assert solve([1, 1, 1, 1, 1]) == 0
        assert solve([1, 2, 3, 1]) == 0
        assert solve([1, 2, 3, 4, 1]) == 1

    print("Part B tests passed.")

    if sliding_window is None:
        print("Skipped optional more_itertools tests.")


def mainA() -> None:
    print("Advent of Code 2021-01")
    data = load_input()
    print(f"Loaded {len(data)} measurements.")

    run_tests_A()

    reportA = solve_A(data)
    assert reportA == solve_A_zip(data)
    assert reportA == solve_A_pairwise(data)

    print(f"Part A: {reportA}")


def main() -> None:
    print("Advent of Code 2021-D01")
    data = load_input()
    print(f"Loaded {len(data)} measurements.")

    run_tests_A()
    run_tests_B()

    reportA = solve_A(data)
    assert reportA == solve_A_zip(data)
    assert reportA == solve_A_pairwise(data)

    reportB = solve_B(data)

    if sliding_window is not None:
        assert reportB == solve_B_sliding_window(data)

    assert reportB == solve_B_optimized(data)

    print(f"Part A: {reportA}")
    print(f"Part B: {reportB}")


if __name__ == "__main__":
    main()

### EOF ###