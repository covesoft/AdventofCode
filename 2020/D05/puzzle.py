# Advent of Code - 2020 - Day 5

from pathlib import Path
import re

TOTAL_COLUMNS = 8 # (0-7, 3 digit binary)
TOTAL_ROWS = 128 # (0-127) 7 digit binary
CODE_F = 0
CODE_B = 1

ROW_LENGTH = 7
COLUMN_LENGTH = 3
PASS_LENGTH = ROW_LENGTH + COLUMN_LENGTH

TOTAL_ROWS = 2 ** ROW_LENGTH
TOTAL_COLUMNS = 2 ** COLUMN_LENGTH
TOTAL_SEATS = TOTAL_ROWS * TOTAL_COLUMNS


def load_input() -> list[str]:
    """Load boarding passes from the input file."""
    return Path(__file__).with_name("input.txt").read_text().splitlines()


def validate_boarding_pass(boarding_pass: str) -> bool:
    """Validate the format of a boarding pass."""
    return re.fullmatch(r"[FB]{7}[LR]{3}", boarding_pass) is not None


def split_boarding_pass(boarding_pass: str) -> tuple[str, str]:
    """Separate row and column instructions."""
    if not validate_boarding_pass(boarding_pass):
        raise ValueError(f"Invalid boarding pass: {boarding_pass!r}")

    return boarding_pass[:ROW_LENGTH], boarding_pass[ROW_LENGTH:]


def decode_row1(instructions: str) -> int:
    """Convert row instructions into a row number."""
    # Convert F and B to binary
    binary = instructions.replace("F", str(CODE_F))
    binary = binary.replace("B", str(CODE_B))

    return int(binary, 2)

ROW_TRANSLATION = str.maketrans({
    "F": "0",
    "B": "1",
})

COLUMN_TRANSLATION = str.maketrans({
    "L": "0",
    "R": "1",
})


def decode_row(instructions: str) -> int:
    """Convert row instructions into a row number."""
    return int(instructions.translate(ROW_TRANSLATION), 2)


def decode_column(instructions: str) -> int:
    """Convert column instructions into a column number."""
    return int(instructions.translate(COLUMN_TRANSLATION), 2)


def decode_boarding_pass(boarding_pass: str) -> tuple[int, int]:
    """Decode a boarding pass into its row and column."""
    row, column = split_boarding_pass(boarding_pass)

    return decode_row(row), decode_column(column)


def get_seat_id(boarding_pass: str) -> int:
    """Calculate the seat ID of a boarding pass."""
    row, column = decode_boarding_pass(boarding_pass)

    return row * TOTAL_COLUMNS + column


def find_highest_seat_id(boarding_passes: list[str]) -> int:
    """Find the highest seat ID among the boarding passes."""
    # Part A
    return max(get_seat_id(passenger) for passenger in boarding_passes)


def find_all_missing_seats1(seat_ids: list[int]) -> list[int]:
    minimum, maximum = min(seat_ids), max(seat_ids)
    missing = list()
    for seat in range(minimum,maximum+1):
        if seat not in seat_ids:
            #print("Found",seat)
            missing.append(seat)
    return missing

def find_all_missing_seats2(seat_ids: list[int]) -> list[int]:
    """Find all unoccupied seats between occupied seat boundaries."""
    minimum, maximum = min(seat_ids), max(seat_ids)
    occupied = set(seat_ids)

    missing = []
    for seat in range(minimum, maximum + 1):
        if seat not in occupied:
            missing.append(seat)

    return missing

def find_all_missing_seats(seat_ids: list[int]) -> list[int]:
    """Find all unoccupied seats between occupied seat boundaries."""
    occupied = set(seat_ids)
    possible = set(range(min(occupied), max(occupied) + 1))

    return sorted(possible - occupied)

def find_missing_seat_id1(seat_ids: list[int]) -> int:
    """Find the missing seat ID according to Part B requirements."""
    # Part B
    answers = find_all_missing_seats(seat_ids)
    #print(answers)
    return answers[0]

def find_missing_seat_id(seat_ids: list[int]) -> int:
    """Find an empty seat with both adjacent seat IDs occupied."""
    occupied = set(seat_ids)

    for seat in find_all_missing_seats(seat_ids):
        if seat - 1 in occupied and seat + 1 in occupied:
            return seat

    raise ValueError("No qualifying missing seat found.")


def get_seat_id_binary(boarding_pass: str) -> int:
    """Decode the entire boarding pass as a binary seat ID."""
    SEAT_TRANSLATION = str.maketrans("FBLR", "0101")

    if not validate_boarding_pass(boarding_pass):
        raise ValueError(f"Invalid boarding pass: {boarding_pass!r}")

    return int(boarding_pass.translate(SEAT_TRANSLATION), 2)

def run_tests_A() -> None:
    """Test boarding pass parsing and decoding."""

    test_row = "FBFBBFF"
    assert decode_row(test_row) == decode_row1(test_row), ("Check your math")

    # Row decoding
    assert decode_row("FFFFFFF") == 0
    assert decode_row("BBBBBBB") == 127
    assert decode_row("FBFBBFF") == 44

    # Column decoding
    assert decode_column("LLL") == 0
    assert decode_column("RRR") == 7
    assert decode_column("RLR") == 5

    #print("Binary decoding tests passed!")

    # Format validation
    assert validate_boarding_pass("FBFBBFFRLR")
    assert validate_boarding_pass("FFFFFFFLLL")
    assert validate_boarding_pass("BBBBBBBRRR")

    assert not validate_boarding_pass("")
    assert not validate_boarding_pass("FBFBBFFRL")
    assert not validate_boarding_pass("FBFBBFFRLRR")
    assert not validate_boarding_pass("FBFBBFXRLR")
    assert not validate_boarding_pass("FBFBBFFRLF")
    assert not validate_boarding_pass("fbfbbffrlr")

    # String splitting
    assert split_boarding_pass("FBFBBFFRLR") == (
        "FBFBBFF", "RLR"
    )

    assert split_boarding_pass("BFFFBBFRRR") == (
        "BFFFBBF", "RRR"
    )

    print("Boarding pass infrastructure tests passed!")

    # Official puzzle examples
    # Boarding pass, row, column, seat ID
    test_cases = [
        ("FBFBBFFRLR", 44, 5, 357),
        ("BFFFBBFRRR", 70, 7, 567),
        ("FFFBBBFRRR", 14, 7, 119),
        ("BBFFBBFRLL", 102, 4, 820),

        # Additional boundary cases
        ("FFFFFFFLLL", 0, 0, 0),
        ("BBBBBBBRRR", 127, 7, 1023),
    ]

    for boarding_pass, row, column, seat_id in test_cases:
        actual = decode_boarding_pass(boarding_pass)

        assert actual == (row, column), (
            f"{boarding_pass}: Expected {(row, column)}, got {actual}"
        )

        actual_id = get_seat_id(boarding_pass)

        assert actual_id == seat_id, (
            f"{boarding_pass}: Expected ID {seat_id}, got {actual_id}"
        )

    # Highest seat ID from the official examples
    assert find_highest_seat_id([
        boarding_pass
        for boarding_pass, _, _, _ in test_cases[:4]
    ]) == 820

    print("Part A tests passed!")


def run_tests_B() -> None:
    """Test missing seat identification using synthetic data."""

    test_cases = [
        ([100, 101, 103, 104], 102),
        ([104, 101, 100, 103], 102),
        ([200, 202, 203, 204], 201),
        ([300, 301, 302, 304], 303),
    ]

    for seat_ids, expected in test_cases:
        actual = find_missing_seat_id(seat_ids)

        assert actual == expected, (
            f"{seat_ids}: Expected {expected}, got {actual}"
        )

    assert find_all_missing_seats([100, 103, 104, 106, 107]) == [
        101, 102, 105
    ]

    assert find_missing_seat_id([100, 103, 104, 106, 107]) == 105

    print("Part B tests passed!")


def main() -> None:
    print("Advent of Code 2020-D05")

    boarding_passes = load_input()
    print(f"Loaded {len(boarding_passes)} boarding passes.")

    # Part A
    run_tests_A()

    reportA = find_highest_seat_id(boarding_passes)
    print(f"Highest seat ID for part A: {reportA}")

    # Part B
    run_tests_B()
    seat_ids = [get_seat_id(p) for p in boarding_passes]
    reportB = find_missing_seat_id(seat_ids)
    print(f"Missing seat ID for part B: {reportB}")


if __name__ == "__main__":
    main()

### EOF ###