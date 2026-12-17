# Advent of Code 2021 - Day 12
# Passage Pathing

from collections import defaultdict
from pathlib import Path

CaveSystem = dict[str, set[str]]
START = "start"
END = "end"


def parse_input(data: str) -> CaveSystem:
    """Build a bidirectional adjacency map of the cave system."""
    caves: CaveSystem = defaultdict(set)
    for line in data.splitlines():
        if not line.strip():
            continue
        left, right = line.strip().split("-")
        caves[left].add(right)
        caves[right].add(left)
    return dict(caves)


def load_input() -> CaveSystem:
    """Load the input file from the puzzle directory."""
    return parse_input(Path(__file__).with_name("input.txt").read_text())


# Part A

def solve_A(caves: CaveSystem) -> int:
    """Count paths that visit each small cave at most once."""
    def count_paths(current: str, visited: set[str]) -> int:
        """Count valid continuations of the current path."""
        if current == END:
            return 1

        if current.islower():
            visited = visited | {current}

        return sum(
            count_paths(neighbor, visited)
            for neighbor in caves.get(current, set())
            if neighbor not in visited
        )

    return count_paths(START, set())


# Part B

def solve_B(caves: CaveSystem) -> int:
    """Count valid paths under the Part B rules."""

    def can_visit(cave: str, visited: dict[str, int]) -> bool:
        """Determine whether a cave may be visited."""
        if cave == START:
            return False

        if cave.isupper():
            return True

        visits = visited.get(cave, 0)

        if visits == 0:
            return True

        if visits == 1:
            return not any(count > 1 for count in visited.values())

        return False

    def count_paths(current: str, visited: dict[str, int]) -> int:
        """Recursively count valid paths from the current cave."""
        if current == END:
            return 1

        if current.islower():
            visited = visited.copy()
            visited[current] = visited.get(current, 0) + 1

        total = 0

        for neighbor in caves.get(current, set()):
            if can_visit(neighbor, visited):
                total += count_paths(neighbor, visited)

        return total

    # Run part B
    return count_paths(START, {})


# Testing

# Official examples: https://adventofcode.com/2021/day/12
TEST_DATA_1 = """\
start-A
start-b
A-c
A-b
b-d
A-end
b-end
"""

TEST_DATA_2 = """\
dc-end
HN-start
start-kj
dc-start
dc-HN
LN-dc
HN-end
kj-sa
kj-HN
kj-dc
"""

TEST_DATA_3 = """\
fs-end
he-DX
fs-he
start-DX
pj-DX
end-zg
zg-sl
zg-pj
pj-he
RW-he
fs-DX
pj-RW
zg-RW
start-pj
he-WI
zg-he
pj-fs
start-RW
"""


def run_tests_parser() -> None:
    """Test bidirectional connections, whitespace, and deduplication."""
    assert parse_input("start-a\na-end") == {
        "start": {"a"},
        "a": {"start", "end"},
        "end": {"a"},
    }
    assert parse_input("\nstart-a\na-start\n\nstart-a\n") == {
        "start": {"a"}, "a": {"start"},
    }
    assert parse_input("") == {}
    print("Parser tests passed.")


def run_tests_A() -> None:
    """Test official examples and synthetic edge cases."""
    assert solve_A(parse_input(TEST_DATA_1)) == 10
    assert solve_A(parse_input(TEST_DATA_2)) == 19
    assert solve_A(parse_input(TEST_DATA_3)) == 226

    # Synthetic tests
    assert solve_A(parse_input("start-end")) == 1
    assert solve_A(parse_input("start-a\nb-end")) == 0
    assert solve_A(parse_input("")) == 0
    # Two paths converge at c; neither may erase the other.
    assert solve_A(parse_input("start-a\nstart-b\na-c\nb-c\nc-end")) == 2
    # A large cave may be revisited through a small cave.
    assert solve_A(parse_input("start-A\nA-b\nA-end")) == 2
    # Reaching end terminates the path immediately.
    assert solve_A(parse_input("start-end\nend-a")) == 1
    # Duplicate connections do not create duplicate paths.
    assert solve_A(parse_input("start-a\na-start\na-end")) == 1

    caves = parse_input(TEST_DATA_1)
    original = {cave: neighbors.copy() for cave, neighbors in caves.items()}
    assert solve_A(caves) == 10
    assert caves == original
    assert solve_A(caves) == 10
    print("Part A tests passed.")


def run_tests_B() -> None:
    """Test Part B against official examples and basic boundaries."""
    assert solve_B(parse_input(TEST_DATA_1)) == 36
    assert solve_B(parse_input(TEST_DATA_2)) == 103
    assert solve_B(parse_input(TEST_DATA_3)) == 3509
    assert solve_B(parse_input("start-end")) == 1
    assert solve_B(parse_input("start-a\nb-end")) == 0
    print("Part B tests passed.")


def main() -> None:
    print("Advent of Code 2021-12: Passage Pathing")
    run_tests_parser()
    run_tests_A()
    run_tests_B()

    caves = load_input()
    print(f"Loaded {len(caves)} caves.")
    reportA = solve_A(caves)
    print(f"Part A: {reportA}")

    reportB = solve_B(caves)
    print(f"Part B: {reportB}")


if __name__ == "__main__":
    main()

### EOF ###