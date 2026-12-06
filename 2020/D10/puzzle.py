# Advent of Code - 2020 - Day 10

from pathlib import Path
from collections import Counter
from itertools import pairwise

OUTLET_JOLTAGE = 0 # Starting value
DEVICE_DIFFERENCE = 3 # Maximum jump


def parse_adapters(data: str) -> list[int]:
    """Parse adapter joltage ratings into a list of integers."""
    return [int(line) for line in data.strip().splitlines()]


def load_input() -> list[int]:
    """Load adapter ratings from the input file."""
    data = Path(__file__).with_name("input.txt").read_text()
    return parse_adapters(data)


def get_device_joltage(adapters: list[int]) -> int:
    """Return the device's built-in adapter joltage."""
    return max(adapters, default=OUTLET_JOLTAGE) + DEVICE_DIFFERENCE


def build_adapter_chain(adapters: list[int]) -> list[int]:
    """Build an ordered chain including the outlet and device."""
    chain = sorted(adapters)
    chain.insert(0, OUTLET_JOLTAGE)
    chain.append(get_device_joltage(adapters))
    return chain

    # or
    return [
        OUTLET_JOLTAGE,
        *sorted(adapters),
        get_device_joltage(adapters),
    ]


# Part A

def count_joltage_differences(
    adapters: list[int],
) -> Counter[int]:
    """Count the joltage differences between consecutive adapters."""
    # Build the correct chain
    chain = build_adapter_chain(adapters=adapters)
    # Count the jumps
    return Counter(
        current - previous
        for previous, current in pairwise(chain)
    )


def calculate_joltage_product(adapters: list[int]) -> int:
    """Return the product of the 1-jolt and 3-jolt difference counts."""
    # Part A solution
    # Find all the joltage jumps
    jumps = count_joltage_differences(adapters=adapters)
    # Calculate the answer
    return jumps[1] * jumps[3]


# Part B

def count_adapter_arrangements(adapters: list[int]) -> int:
    """Count all distinct valid adapter arrangements."""

    chain = build_adapter_chain(adapters)

    ways: dict[int, int] = {
        OUTLET_JOLTAGE: 1,
    }

    for adapter in chain[1:]:
        # Calculate the number of ways to reach
        # this adapter using previously calculated values.
        # For any adapter,
        # W(j) = W(j-1) + W(j-2) + W(j-3)
        new_ways_here = sum(
            ways.get(adapter - jump, 0)
            for jump in range(1, DEVICE_DIFFERENCE + 1)
        )
        # Store the result
        ways[adapter] = new_ways_here

    # Return the number of ways to reach the device.
    return ways[chain[-1]]




# Testing

TEST_DATA_SMALL = """16
10
15
5
1
11
7
19
6
12
4"""

TEST_DATA_LARGE = """28
33
18
42
31
14
46
20
48
47
24
23
49
45
19
38
39
11
1
32
25
35
8
17
7
9
4
2
34
10
3"""


def run_tests_parser() -> None:
    """Test input parsing and device joltage calculations."""

    small = parse_adapters(TEST_DATA_SMALL)
    large = parse_adapters(TEST_DATA_LARGE)

    assert len(small) == 11
    assert len(large) == 31

    assert small[0] == 16
    assert small[-1] == 4

    assert parse_adapters("3\n1\n2\n") == [3, 1, 2]
    assert parse_adapters("42") == [42]
    assert parse_adapters("") == []

    assert get_device_joltage(small) == 22
    assert get_device_joltage(large) == 52
    assert get_device_joltage([3, 1, 2]) == 6
    assert get_device_joltage([]) == 3

    print("Parser tests passed!")


def run_tests_adapter_chain() -> None:
    """Test adapter chain construction."""

    adapters = parse_adapters(TEST_DATA_SMALL)
    original = adapters.copy()

    expected = [
        0, 1, 4, 5, 6, 7, 10,
        11, 12, 15, 16, 19, 22,
    ]

    assert build_adapter_chain(adapters) == expected

    # Ensure the original input was not modified
    assert adapters == original

    # Unsorted input
    assert build_adapter_chain([3, 1, 2]) == [
        0, 1, 2, 3, 6,
    ]

    # Single adapter
    assert build_adapter_chain([3]) == [0, 3, 6]

    # No external adapters
    assert build_adapter_chain([]) == [0, 3]

    print("Adapter chain tests passed!")


def run_tests_A() -> None:
    """Test joltage difference counting and Part A."""

    run_tests_adapter_chain()

    small = parse_adapters(TEST_DATA_SMALL)
    large = parse_adapters(TEST_DATA_LARGE)

    # Official small example
    differences = count_joltage_differences(small)

    assert differences.get(1, 0) == 7
    assert differences.get(2, 0) == 0
    assert differences.get(3, 0) == 5

    # Official large example
    differences = count_joltage_differences(large)

    assert differences.get(1, 0) == 22
    assert differences.get(2, 0) == 0
    assert differences.get(3, 0) == 10

    # Include a 2-jolt difference
    differences = count_joltage_differences([1, 3, 6])

    assert differences.get(1, 0) == 1
    assert differences.get(2, 0) == 1
    assert differences.get(3, 0) == 2

    # Official Part A answers
    assert calculate_joltage_product(small) == 35
    assert calculate_joltage_product(large) == 220

    # Additional tests
    assert calculate_joltage_product([1]) == 1
    assert calculate_joltage_product([3]) == 0
    assert calculate_joltage_product([1, 2, 3]) == 3
    assert calculate_joltage_product([]) == 0

    print("All Part A tests passed!")


def run_tests_B() -> None:
    """Test adapter arrangement counting."""

    small = parse_adapters(TEST_DATA_SMALL)
    large = parse_adapters(TEST_DATA_LARGE)

    # Official examples
    assert count_adapter_arrangements(small) == 8
    assert count_adapter_arrangements(large) == 19208

    # Only one possible arrangement
    assert count_adapter_arrangements([]) == 1
    assert count_adapter_arrangements([1]) == 1
    assert count_adapter_arrangements([3]) == 1
    assert count_adapter_arrangements([3, 6, 9]) == 1

    # Multiple possible arrangements
    assert count_adapter_arrangements([1, 2]) == 2
    assert count_adapter_arrangements([1, 2, 3]) == 4
    assert count_adapter_arrangements([1, 2, 3, 4]) == 7

    # Unsorted input
    assert count_adapter_arrangements([3, 1, 2]) == 4

    # Impossible arrangements
    assert count_adapter_arrangements([4]) == 0
    assert count_adapter_arrangements([1, 5]) == 0

    # Ensure the original input was not modified
    original = small.copy()
    count_adapter_arrangements(small)
    assert small == original

    print("All Part B tests passed!")


def main() -> None:
    print("Advent of Code 2020-D10")

    adapters = load_input()

    print(f"Loaded {len(adapters)} adapters.")
    print(f"Device joltage: {get_device_joltage(adapters)}")

    run_tests_parser()

    # Part A
    run_tests_A()
    reportA = calculate_joltage_product(adapters)
    print(f"Joltage product for part A: {reportA}")

    # Part B
    run_tests_B()
    reportB = count_adapter_arrangements(adapters)
    print(f"Adapter arrangements for part B: {reportB}")


if __name__ == "__main__":
    main()

### EOF ###