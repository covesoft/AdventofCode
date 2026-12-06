# Advent of Code - 2020 - Day 7

from pathlib import Path
from collections import defaultdict
import re

TARGET_BAG = "shiny gold"


def parse_rules(data: str) -> list[str]:
    """Parse luggage rules into individual strings."""
    return data.strip().splitlines()


def load_input() -> list[str]:
    """Load luggage rules from the input file."""
    data = Path(__file__).with_name("input.txt").read_text()
    return parse_rules(data)




def count_goldbag_containers1(rules: list[str]) -> int:
    """Count bag colors that can eventually contain a shiny gold bag."""
    # Preliminary investigation
    foundqty = len([
        line for line in rules
        if "shiny gold bag" in line[1:]
    ])
    print(f"I found {foundqty} direct containers for SGB:")
    for line in rules:
        if "shiny gold bag" in line[1:]:
            print("-", line)
    print()
    containers_map = build_container_map(rules)
    print(containers_map)

    # recursively compile all bags that ultimately contain a SGB
    unique_containers = 0
    # for every direct container, find all parent containers, then merge the set
    return unique_containers
    



# Part A
def build_container_map(
    rules: list[str]
) -> dict[str, set[str]]:
    """Map each bag color to its possible direct containers."""
    containers: dict[str, set[str]] = defaultdict(set)

    for rule in rules:
        parent, contents = rule.split(" bags contain ")

        # Extract child bag colors, ignoring quantities
        children = re.findall(r"\d+ ([a-z ]+?) bags?", contents)

        for child in children:
            containers[child].add(parent)

    return containers


def count_goldbag_containers(rules: list[str]) -> int:
    """Count bag colors that can eventually contain a shiny gold bag."""
    containers_map = build_container_map(rules)

    # Initialize our graph traversal
    discovered: set[str] = set()
    pending: list[str] = [TARGET_BAG]

    # Continue until all discovered bags have been investigated
    while pending:
        current = pending.pop()

        # Find direct containers
        parents = containers_map.get(current, set())

        # Exclude previously discovered containers
        new_containers = parents - discovered

        # Remember newly discovered containers
        discovered.update(new_containers)

        # Schedule new containers for investigation
        pending.extend(new_containers)

    return len(discovered)

# Part B
def build_contents_map(
    rules: list[str]
) -> dict[str, dict[str, int]]:
    """Map each bag color to its direct contents and quantities."""
    contents_map: dict[str, dict[str, int]] = {}

    for rule in rules:
        parent, contents = rule.split(" bags contain ")

        children = re.findall(
            r"(\d+) ([a-z ]+?) bags?", contents
        )

        contents_map[parent] = {
            child: int(quantity)
            for quantity, child in children
        }

    return contents_map


def count_goldbag_contents(rules: list[str]) -> int:
    """Count individual bags required inside a shiny gold bag."""
    # Part B
    contents_map = build_contents_map(rules)

    pending: list[tuple[str, int]] = [(TARGET_BAG, 1)]
    total = 0

    while pending:
        current, multiplier = pending.pop()

        for child, quantity in contents_map[current].items():
            count = multiplier * quantity
            total += count
            pending.append((child, count))

    return total


def count_goldbag_contents_recursive(rules: list[str]) -> int:
    """Recursively count all bags inside a shiny gold bag."""
    contents_map = build_contents_map(rules)

    def count_contents(bag: str) -> int:
        return sum(
            quantity * (1 + count_contents(child))
            for child, quantity in contents_map[bag].items()
        )

    return count_contents(TARGET_BAG)


def count_goldbag_contents_cached(rules: list[str]) -> int:
    """Recursively count bags, caching previously computed totals."""
    from functools import cache
    contents_map = build_contents_map(rules)

    @cache
    def count_contents(bag: str) -> int:
        return sum(
            quantity * (1 + count_contents(child))
            for child, quantity in contents_map[bag].items()
        )

    return count_contents(TARGET_BAG)


TEST_DATA = """light red bags contain 1 bright white bag, 2 muted yellow bags.
dark orange bags contain 3 bright white bags, 4 muted yellow bags.
bright white bags contain 1 shiny gold bag.
muted yellow bags contain 2 shiny gold bags, 9 faded blue bags.
shiny gold bags contain 1 dark olive bag, 2 vibrant plum bags.
dark olive bags contain 3 faded blue bags, 4 dotted black bags.
vibrant plum bags contain 5 faded blue bags, 6 dotted black bags.
faded blue bags contain no other bags.
dotted black bags contain no other bags."""

TEST_DATA_B = """shiny gold bags contain 2 dark red bags.
dark red bags contain 2 dark orange bags.
dark orange bags contain 2 dark yellow bags.
dark yellow bags contain 2 dark green bags.
dark green bags contain 2 dark blue bags.
dark blue bags contain 2 dark violet bags.
dark violet bags contain no other bags."""


def run_tests_A() -> None:
    """Test Part A against the official puzzle example."""
    rules = parse_rules(TEST_DATA)

    # Parser tests
    assert len(rules) == 9
    assert rules[0].startswith("light red bags")
    assert rules[-1] == "dotted black bags contain no other bags."

    # Official example
    actual = count_goldbag_containers(rules)

    assert actual == 4, (
        f"Expected 4 bag colors, got {actual}"
    )

    # Reverse adjacency map tests
    containers = build_container_map(rules)

    assert containers["shiny gold"] == {
        "bright white", "muted yellow"
    }

    assert containers["bright white"] == {
        "light red", "dark orange"
    }

    assert containers["muted yellow"] == {
        "light red", "dark orange"
    }

    assert containers.get("light red", set()) == set()
    assert containers.get("dark orange", set()) == set()

    # Traversal edge cases
    assert count_goldbag_containers([
        "shiny gold bags contain no other bags."
    ]) == 0

    assert count_goldbag_containers([
        "bright white bags contain 1 shiny gold bag.",
        "shiny gold bags contain no other bags."
    ]) == 1

    # Multiple paths to the same container
    assert count_goldbag_containers([
        "light red bags contain 1 bright white bag, 1 muted yellow bag.",
        "bright white bags contain 1 shiny gold bag.",
        "muted yellow bags contain 1 shiny gold bag.",
        "shiny gold bags contain no other bags."
    ]) == 3

    print("Part A tests passed!")


def run_tests_B() -> None:
    """Test Part B against the official puzzle examples."""
    test_cases = [
        (TEST_DATA, 32),
        (TEST_DATA_B, 126),
    ]

    for i, (data, expected) in enumerate(test_cases, start=1):
        rules = parse_rules(data)
        actual = count_goldbag_contents(rules)
        actual2 = count_goldbag_contents_recursive(rules)

        assert actual == expected, (
            f"Example {i}: Expected {expected}, got {actual}"
        )

        assert actual2 == expected, (
            f"Example {i}: Expected {expected}, got {actual} from recursion"
        )

    # Forward adjacency map tests
    contents = build_contents_map(parse_rules(TEST_DATA))

    assert contents["shiny gold"] == {
        "dark olive": 1,
        "vibrant plum": 2,
    }

    assert contents["faded blue"] == {}

    # Empty bag
    assert count_goldbag_contents([
        "shiny gold bags contain no other bags."
    ]) == 0

    # Quantity multiplication
    assert count_goldbag_contents([
        "shiny gold bags contain 3 dark red bags.",
        "dark red bags contain 4 dark blue bags.",
        "dark blue bags contain no other bags.",
    ]) == 15  # 3 + (3 * 4)

    # Compare all three implementations
    for data in (TEST_DATA, TEST_DATA_B):
        rules = parse_rules(data)

        assert (
            count_goldbag_contents(rules)
            == count_goldbag_contents_recursive(rules)
            == count_goldbag_contents_cached(rules)
        )

    print("Part B tests passed!")


def main() -> None:
    print("Advent of Code 2020-D07")

    rules = load_input()
    print(f"Loaded {len(rules)} luggage rules.")

    # Part A
    run_tests_A()
    reportA = count_goldbag_containers(rules)
    print(f"Ultimate SGB containers for part A: {reportA}")

    # Part B
    run_tests_B()
    reportB = count_goldbag_contents(rules)
    print(f"Required bags for part B: {reportB}")


if __name__ == "__main__":
    main()

### EOF ###