# Advent of Code - 2020 - Day 6

from pathlib import Path


def parse_groups(data: str) -> list[list[str]]:
    """Parse customs declarations into groups of passengers."""
    return [
        group.split()
        for group in data.strip().split("\n\n")
    ]


def load_input() -> list[list[str]]:
    """Load customs declaration groups from the input file."""
    data = Path(__file__).with_name("input.txt").read_text()
    return parse_groups(data)




def count_group_yesses_A(group: list[str]) -> int:
    """Count questions answered yes by anyone in the group."""
    yesses = set("".join(group))
    return len(yesses)


def count_all_yesses_A(groups: list[list[str]]) -> int:
    """Count total unique yes answers across all groups."""
    return sum(count_group_yesses_A(group) for group in groups)



def count_group_yesses_B1(group: list[str]) -> int:
    """Count questions answered yes by everyone in the group."""
    yesses = set(group[0])

    for passenger in group[1:]:
        yesses &= set(passenger)

    return len(yesses)

def count_group_yesses_B(group: list[str]) -> int:
    """Count questions answered yes by everyone in the group."""
    return len(set.intersection(*(set(p) for p in group)))


def count_all_yesses_B(groups: list[list[str]]) -> int:
    """Count total unanimous yes answers across all groups."""
    return sum(count_group_yesses_B(group) for group in groups)


TEST_DATA = """abc

a
b
c

ab
ac

a
a
a
a

b"""


def run_tests_A() -> None:
    """Test Part A against the official puzzle examples."""
    groups = parse_groups(TEST_DATA)

    # Parser tests
    assert len(groups) == 5
    assert groups == [
        ["abc"],
        ["a", "b", "c"],
        ["ab", "ac"],
        ["a", "a", "a", "a"],
        ["b"],
    ]

    # Individual group tests
    expected = [3, 3, 3, 1, 1]

    for i, (group, answer) in enumerate(
        zip(groups, expected), start=1
    ):
        actual = count_group_yesses_A(group)
        assert actual == answer, (
            f"Group {i}: Expected {answer}, got {actual}"
        )

    # Official total
    assert count_all_yesses_A(groups) == 11

    # Additional edge cases
    assert count_group_yesses_A(["a"]) == 1
    assert count_group_yesses_A(["abc", "abc"]) == 3
    assert count_group_yesses_A(["abc", "def"]) == 6
    assert count_group_yesses_A(
        ["abcdefghijklmnopqrstuvwxyz"]
    ) == 26

    print("Part A tests passed!")


def run_tests_B() -> None:
    """Test Part B against the official puzzle examples."""
    groups = parse_groups(TEST_DATA)

    expected = [3, 0, 1, 1, 1]

    for i, (group, answer) in enumerate(
        zip(groups, expected), start=1
    ):
        actual = count_group_yesses_B(group)
        assert actual == answer, (
            f"Group {i}: Expected {answer}, got {actual}"
        )

    # Official total
    assert count_all_yesses_B(groups) == 6

    # Additional edge cases
    assert count_group_yesses_B(["abc"]) == 3
    assert count_group_yesses_B(["abc", "abc"]) == 3
    assert count_group_yesses_B(["abc", "def"]) == 0
    assert count_group_yesses_B(["abc", "bcd", "cde"]) == 1

    print("Part B tests passed!")


def main() -> None:
    print("Advent of Code 2020-D06")

    groups = load_input()
    print(f"Loaded {len(groups)} groups.")

    passenger_count = sum(len(group) for group in groups)
    print(f"Loaded {passenger_count} passengers.")

    # Part A - set union
    run_tests_A()
    reportA = count_all_yesses_A(groups)
    print(f"Total yes answers for part A: {reportA}")

    # Part B - set intersection
    run_tests_B()
    reportB = count_all_yesses_B(groups)
    print(f"Total yes answers for part B: {reportB}")


if __name__ == "__main__":
    main()

### EOF ###