# Advent of Code - 2021 - Day 03
# Binary Diagnostic

from pathlib import Path


def parse_input(data: str) -> list[str]:
    """Parse the binary diagnostic report."""
    return data.strip().splitlines()


def load_input() -> list[str]:
    """Load the diagnostic report from the puzzle directory."""
    return parse_input(Path(__file__).with_name("input.txt").read_text())


# Part A

def solve_A(data: list[str]) -> int:
    """Calculate the submarine's power consumption."""
    values = len(data)  # height

    # Look vertically through all binary numbers by column
    gamma = "".join(
        "1" if column.count("1") > values // 2 else "0"
        for column in zip(*data)
    )

    # Find the inverse
    epsilon = gamma.translate(str.maketrans("01", "10"))

    # Convert to decimal
    gamma_out, epsilon_out = int(gamma, 2), int(epsilon, 2)

    return gamma_out * epsilon_out


# Part B

def solve_B(data: list[str]) -> int:
    """Calculate the submarine's life support rating."""

    def find_co2_scrubber_rating(readings: list[str]) -> int:
        """Determine the CO2 scrubber rating."""
        candidates = readings.copy()
        column = 0 # python zero indexing starts left
        while len(candidates) > 1:
            # determine the least common value (0 or 1)
            # Count bits in the current column
            bits = [value[column] for value in candidates]
            zeros = bits.count("0")
            ones = bits.count("1")

            # Keep the least common value, favoring 0 on ties
            digit = "1" if ones < zeros else "0"

            # Discard now-invalid entries
            candidates = [
                value for value in candidates
                if value[column] == digit
            ]

            # Advance to the next column
            column += 1

        assert len(candidates) == 1
        answer = candidates[0]
        return int(answer, 2)

    def find_oxygen_generator_rating(readings: list[str]) -> int:
        """Determine the oxygen generator rating."""
        candidates = readings.copy()
        column = 0

        while len(candidates) > 1:
            # Count bits in the current column
            bits = [value[column] for value in candidates]
            zeros = bits.count("0")
            ones = bits.count("1")

            # Keep the most common value, favoring 1 on ties
            digit = "1" if ones >= zeros else "0"

            # Discard now-invalid entries
            candidates = [
                value for value in candidates
                if value[column] == digit
            ]

            # Advance to the next column
            column += 1

        assert len(candidates) == 1
        answer = candidates[0]
        return int(answer, 2)

    return (
        find_oxygen_generator_rating(data)
        * find_co2_scrubber_rating(data)
    )


# Testing

TEST_DATA = """\
00100
11110
10110
10111
10101
01111
00111
11100
10000
11001
00010
01010
"""


def run_tests_parser() -> None:
    """Test diagnostic report parsing."""
    assert parse_input("") == []
    assert parse_input("00100") == ["00100"]
    assert parse_input("001\n010\n100") == [
        "001",
        "010",
        "100",
    ]

    data = parse_input(TEST_DATA)

    assert len(data) == 12
    assert all(len(row) == 5 for row in data)
    assert data[0] == "00100"
    assert data[-1] == "01010"

    print("Parser tests passed.")


def run_tests_A() -> None:
    """Test Part A against official and synthetic examples."""
    # Official example
    assert solve_A(parse_input(TEST_DATA)) == 198

    # Synthetic edge cases
    assert solve_A(["0"]) == 0
    assert solve_A(["1"]) == 0
    assert solve_A(["101"]) == 10
    assert solve_A(["010"]) == 10

    assert solve_A(["111", "111", "111"]) == 0
    assert solve_A(["000", "000", "000"]) == 0
    assert solve_A(["101", "100", "001"]) == 10
    assert solve_A(["110", "100", "010"]) == 6

    # Input immutability
    data = parse_input(TEST_DATA)
    original = data.copy()
    solve_A(data)
    assert data == original

    print("Part A tests passed.")


def run_tests_B() -> None:
    """Test Part B against official and synthetic examples."""
    # Official example
    assert solve_B(parse_input(TEST_DATA)) == 230

    # Synthetic examples
    assert solve_B(["0", "1"]) == 0
    assert solve_B(["01", "10"]) == 2
    assert solve_B(["01", "11"]) == 3
    assert solve_B(["01", "10", "11"]) == 3
    assert solve_B(["001", "010", "101", "110"]) == 6

    # Input immutability
    data = parse_input(TEST_DATA)
    original = data.copy()
    solve_B(data)
    assert data == original

    print("Part B tests passed.")


def main() -> None:
    print("Advent of Code 2021-03")
    data = load_input()
    print(f"Loaded {len(data)} diagnostic readings.")

    run_tests_parser()

    run_tests_A()
    reportA = solve_A(data)
    print(f"Part A: {reportA}")

    run_tests_B()
    reportB = solve_B(data)
    print(f"Part B: {reportB}")


if __name__ == "__main__":
    main()

### EOF ###