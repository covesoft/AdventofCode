# Advent of Code - 2020 - Day 2

from pathlib import Path


def read_input() -> list[str]:
    """Load password entries from the input file."""
    return Path(__file__).with_name("input.txt").read_text().splitlines()


def check_sled_passwords(data: list[str]) -> str:
    """Validate password entries and report the results."""
    # Part A
    def check_password(
        minimum: int,
        maximum: int,
        char: str,
        password: str
    ) -> bool:
        return minimum <= password.count(char) <= maximum

    passed = 0

    for entry in data:
        # Parse the entry into its components
        limits, char, password = entry.split()
        minimum, maximum = map(int, limits.split("-"))
        char = char.rstrip(":")

        passed += int(check_password(
            minimum, maximum, char, password
        ))

    if len(data) == 1:
        return f"The password {'passed' if passed else 'failed'}."

    return f"Of {len(data)} passwords, {passed} passed the criterion."



def check_OTCAS_passwords(data: list[str]) -> str:
    """Validate password entries and report the results."""
    # Part B
    def check_password(
        first: int,
        second: int,
        char: str,
        password: str
    ) -> bool:
        return sum(( # convert to 0 index and check for exactly 1
            password[first - 1] == char,
            password[second - 1] == char
        )) == 1
        return (password[first - 1] == char) ^ (
            password[second - 1] == char
        )
        return (password[first - 1] == char) != (
            password[second - 1] == char
        )

    passed = 0

    for entry in data:
        # Parse the entry into its components
        limits, char, password = entry.split()
        posA, posB = map(int, limits.split("-"))
        char = char.rstrip(":")

        passed += int(check_password(
            posA, posB, char, password
        ))

    if len(data) == 1:
        return f"The password {'passed' if passed else 'failed'}."

    return f"Of {len(data)} passwords, {passed} passed the criterion."



def main() -> None:
    print("Advent of Code 2020-D02")

    def run_tests_A() -> None:
        """Test password validation against the puzzle examples."""
        test_cases = [
            ("1-3 a: abcde", "The password passed."),
            ("1-3 b: cdefg", "The password failed."),
            ("2-9 c: ccccccccc", "The password passed."),
        ]

        for test_password, expected in test_cases:
            actual = check_sled_passwords([test_password])
            assert actual == expected, (
                f"{test_password}: Expected {expected}, got {actual}"
            )

        # Test multiple entries
        assert check_sled_passwords([
            entry for entry, _ in test_cases
        ]) == "Of 3 passwords, 2 passed the criterion."

        print("Part A tests passed!")

    def run_tests_B() -> None:
        """Test OTCAS password validation."""
        test_cases = [
            # Official puzzle examples
            ("1-3 a: abcde", "The password passed."),
            ("1-3 b: cdefg", "The password failed."),
            ("2-9 c: ccccccccc", "The password failed."),

            # Additional boundary cases
            ("1-5 a: bbbba", "The password passed."),
            ("1-5 a: abbba", "The password failed."),
            ("1-2 a: ab", "The password passed."),
            ("1-2 a: ba", "The password passed."),
        ]

        for test_password, expected in test_cases:
            actual = check_OTCAS_passwords([test_password])
            assert actual == expected, (
                f"{test_password}: Expected {expected}, got {actual}"
            )

        assert check_OTCAS_passwords([
            entry for entry, _ in test_cases
        ]) == "Of 7 passwords, 4 passed the criterion."

        print("Part B tests passed!")

    run_tests_A()
    run_tests_B()

    entries = read_input()

    # Part A
    reportA = check_sled_passwords(entries)
    print(reportA)

    # Part B
    reportB = check_OTCAS_passwords(entries)
    print(reportB)

if __name__ == "__main__":
    main()

### EOF ###