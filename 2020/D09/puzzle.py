
# Advent of Code - 2020 - Day 9

from pathlib import Path

PREAMBLE_SIZE = 25


def parse_numbers(data: str) -> list[int]:
    """Parse XMAS data into a list of integers."""
    return [int(line) for line in data.strip().splitlines()]


def load_input() -> list[int]:
    """Load the XMAS transmission from the input file."""
    data = Path(__file__).with_name("input.txt").read_text()
    return parse_numbers(data)


# Part A
def is_valid_number(number: int, preamble: list[int]) -> bool:
    """Determine whether a number is valid under the XMAS rules."""
    seen: set[int] = set()

    for x in preamble:
        if number - x in seen:
            return True

        seen.add(x)

    return False


def find_invalid_number1(
    numbers: list[int],
    preamble_size: int = PREAMBLE_SIZE,
) -> int | None:
    """Find the first number that violates the XMAS rules."""
    # Part A solution
    # Skip preamble
    # Then, for each subsequent value, check against the trailing preamble.
    # When an invalid value is found, return it

    for position, value in enumerate(
        numbers[preamble_size:],
        start=preamble_size,
    ):
        preamble = numbers[position - preamble_size:position]

        if not is_valid_number(value, preamble):
            return value

    return None


def find_invalid_number(
    numbers: list[int],
    preamble_size: int = PREAMBLE_SIZE,
) -> int | None:
    """Find the first number that violates the XMAS rules."""

    for position in range(preamble_size, len(numbers)):
        value = numbers[position]
        preamble = numbers[position - preamble_size:position]

        if not is_valid_number(value, preamble):
            return value

    return None

# Part B
def find_contiguous_section_by_sum_mockup(
    numbers: list[int],
    target_sum: int,
) -> list[int]:
    """Find a contiguous section of at least two numbers
    whose sum equals the target."""
    top, btm = 0, 1
    register = 0
    while register != target_sum:
        if register < target_sum:
            btm += 1
            register += numbers[btm]
        elif register > target_sum:
            top += 1
            register -= numbers[top]
        
    section = numbers[top:btm]
    return section


def find_contiguous_section_by_sum(
    numbers: list[int],
    target_sum: int,
) -> list[int]:
    """Find a contiguous section of at least two numbers
    whose sum equals the target."""

    left, right = 0, 0
    running_sum = 0

    while True:
        # running_sum == sum(numbers[left:right])
        if running_sum == target_sum and right - left >= 2:
            return numbers[left:right]

        if running_sum > target_sum:
            running_sum -= numbers[left]
            left += 1

        elif right < len(numbers):
            running_sum += numbers[right]
            right += 1

        else:
            raise ValueError("No matching contiguous section found.")

def find_contiguous_section_by_sum_alternate(
    numbers: list[int],
    target_sum: int,
) -> list[int]:
    """Find a contiguous section of at least two numbers
    whose sum equals the target."""

    left = 0
    running_sum = 0

    for right, value in enumerate(numbers):
        running_sum += value

        while running_sum > target_sum:
            running_sum -= numbers[left]
            left += 1

        if running_sum == target_sum and right - left >= 1:
            return numbers[left:right + 1]

    raise ValueError("No matching contiguous section found.")


def find_encryption_weakness(
    numbers: list[int],
    preamble_size: int = PREAMBLE_SIZE,
) -> int:
    """Find the encryption weakness in the XMAS transmission."""
    # Part B solution
    # get Part A's answer, again..sorry!
    target = find_invalid_number(numbers=numbers,preamble_size=preamble_size)
    if target is None:
        raise ValueError("No invalid number found.")
    # Find a 2 or more values contiguous section that sums to our target
    answer = find_contiguous_section_by_sum(numbers, target)
    # Calculate the 'weakness'
    return min(answer) + max(answer)




# Testing
TEST_PREAMBLE_SIZE = 5
TEST_DATA = """35
20
15
25
47
40
62
55
65
95
102
117
150
182
127
219
299
277
309
576"""


def run_tests_parser() -> None:
    """Test XMAS transmission parsing."""
    numbers = parse_numbers(TEST_DATA)

    assert len(numbers) == 20
    assert numbers[:5] == [35, 20, 15, 25, 47]
    assert numbers[-1] == 576

    assert parse_numbers("1\n2\n3\n") == [1, 2, 3]
    assert parse_numbers("42") == [42]
    assert parse_numbers("") == []

    print("Parser tests passed!")


def run_tests_A() -> None:
    """Test individual number validation and Part A."""

    # Official preamble validation examples
    preamble = list(range(1, 26))

    assert is_valid_number(26, preamble)
    assert is_valid_number(49, preamble)
    assert not is_valid_number(100, preamble)
    assert not is_valid_number(50, preamble)

    # Small preamble tests
    preamble = [5, 10, 15, 20, 25]

    assert is_valid_number(15, preamble)
    assert is_valid_number(35, preamble)
    assert is_valid_number(45, preamble)
    assert not is_valid_number(10, preamble)
    assert not is_valid_number(50, preamble)
    assert not is_valid_number(100, preamble)

    # Official Part A example
    numbers = parse_numbers(TEST_DATA)

    actual = find_invalid_number(
        numbers,
        preamble_size=TEST_PREAMBLE_SIZE,
    )

    assert actual == 127, (
        f"Expected invalid number 127, got {actual}"
    )

    # First number after preamble is invalid
    assert find_invalid_number(
        [1, 2, 3, 4, 5, 100],
        preamble_size=5,
    ) == 100

    # Verify that the preamble moves forward
    assert find_invalid_number(
        [1, 2, 3, 4, 5, 9, 10],
        preamble_size=5,
    ) == 10

    # Verify that the first invalid number is returned
    assert find_invalid_number(
        [1, 2, 3, 4, 5, 100, 200],
        preamble_size=5,
    ) == 100

    print("All Part A tests passed!")


def run_tests_contiguous_section() -> None:
    assert find_contiguous_section_by_sum(
        [1, 2, 3, 4, 5], 9
    ) == [2, 3, 4] or find_contiguous_section_by_sum(
        [1, 2, 3, 4, 5], 9
    ) == [4, 5]

    assert find_contiguous_section_by_sum(
        [10, 20, 30, 40], 50
    ) == [20, 30]

    assert find_contiguous_section_by_sum(
        [35, 20, 15, 25, 47, 40, 62], 127
    ) == [15, 25, 47, 40]

    # Cannot use a single number as the answer
    assert find_contiguous_section_by_sum(
        [10, 2, 3, 5], 10
    ) == [2, 3, 5]

    # Match at the beginning
    assert find_contiguous_section_by_sum(
        [3, 4, 20, 30], 7
    ) == [3, 4]

    # Match at the end
    assert find_contiguous_section_by_sum(
        [100, 200, 3, 4], 7
    ) == [3, 4]

    # Match the entire list
    assert find_contiguous_section_by_sum(
        [1, 2, 3], 6
    ) == [1, 2, 3]

    # Multiple removals required
    assert find_contiguous_section_by_sum(
        [2, 3, 20, 4, 5], 9
    ) == [4, 5]

    # Reject a single-element match
    assert find_contiguous_section_by_sum(
        [9, 4, 5], 9
    ) == [4, 5]

    # No solution exists
    try:
        find_contiguous_section_by_sum([1, 2, 3], 100)
    except ValueError:
        pass
    else:
        raise AssertionError("Expected ValueError")
    print("Contiguous section tests passed!")

def run_tests_B() -> None:
    """Test Part B against the official puzzle example."""

    run_tests_contiguous_section()

    numbers = parse_numbers(TEST_DATA)

    actual = find_encryption_weakness(
        numbers,
        preamble_size=TEST_PREAMBLE_SIZE,
    )

    assert actual == 62, (
        f"Expected encryption weakness 62, got {actual}"
    )

    print("All Part B tests passed!")




def main() -> None:
    print("Advent of Code 2020-D09")

    numbers = load_input()

    print(f"Loaded {len(numbers)} numbers.")
    print(f"Preamble size: {PREAMBLE_SIZE}")

    run_tests_parser()

    # Part A
    run_tests_A()
    reportA = find_invalid_number(numbers)
    print(f"First invalid number for part A: {reportA}")

    # Part B
    run_tests_B()
    reportB = find_encryption_weakness(numbers)
    print(f"Encryption weakness for part B: {reportB}")


if __name__ == "__main__":
    main()

### EOF ###