# Advent of Code - 2021 - Day 14
# Extended Polymerization

from collections import Counter
from itertools import pairwise
from pathlib import Path

Rules = dict[str, str]
PART_A_STEPS = 10
PART_B_STEPS = 40


def parse_input(data: str) -> tuple[str, Rules]:
    """Parse the polymer template and pair insertion rules."""
    template, *lines = data.strip().splitlines()
    rules: Rules = {}
    for line in lines:
        if line.strip():
            pair, element = line.strip().split(" -> ")
            rules[pair] = element
    return template.strip(), rules


def load_input() -> tuple[str, Rules]:
    """Load input.txt from the puzzle directory."""
    return parse_input(Path(__file__).with_name("input.txt").read_text())


# Part A

def insert_elements(polymer: str, rules: Rules) -> str:
    """Perform one simultaneous round of pair insertion."""
    if len(polymer) < 2:
        return polymer

    output: list[str] = [polymer[0]]

    for alpha, omega in pairwise(polymer):
        gamma = rules.get(f"{alpha}{omega}", "")
        output.extend((gamma, omega))

    return "".join(output) # mutable list to immutable string


def grow_polymer(template: str, rules: Rules, steps: int) -> str:
    """Grow the polymer for the requested number of steps."""
    polymer = template

    for _ in range(steps): # turns
        polymer = insert_elements(polymer, rules)

    return polymer


def score_polymer(polymer: str) -> int:
    """Return the difference between most and least common element counts."""
    counts = Counter(polymer)

    if not counts:
        return 0

    return max(counts.values()) - min(counts.values())


def solve_A(template: str, rules: Rules) -> int:
    """Solve Part A after ten insertion steps."""
    return score_polymer(grow_polymer(template, rules, PART_A_STEPS))


# Part B

def count_polymer_elements(
    template: str, rules: Rules, steps: int
) -> Counter[str]:
    """Count polymer elements without constructing the polymer."""

    pair_counts = Counter(
        alpha + omega for alpha, omega in pairwise(template)
    )
    element_counts = Counter(template)

    for _ in range(steps):
        next_pairs: Counter[str] = Counter()

        for pair, count in pair_counts.items():
            alpha, omega = pair
            gamma = rules.get(pair)

            if gamma is None:
                next_pairs[pair] += count
                continue

            # Each original pair produces two new pairs.
            next_pairs[alpha + gamma] += count
            next_pairs[gamma + omega] += count

            # Count the newly inserted elements.
            element_counts[gamma] += count

        # Advance to the next generation.
        pair_counts = next_pairs

    return element_counts


def solve_B(template: str, rules: Rules) -> int:
    """Solve Part B after forty insertion steps."""
    counts = count_polymer_elements(
        template, rules, PART_B_STEPS
    )

    if not counts:
        return 0

    return max(counts.values()) - min(counts.values())


# Testing

TEST_DATA = """NNCB

CH -> B
HH -> N
CB -> H
NH -> C
HB -> C
HC -> B
HN -> C
NN -> C
BH -> H
NC -> B
NB -> B
BN -> B
BB -> N
BC -> B
CC -> N
CN -> C
"""

# Official intermediate polymers, starting at step zero.
TEST_POLYMERS = (
    "NNCB",
    "NCNBCHB",
    "NBCCNBBBCBHCB",
    "NBBBCNCCNBBNBNBBCHBHHBCHB",
    "NBBNBNBBCCNBCNCCNBBNBBNBBBNBBNBBCBHCBHHNHCBBCBHCB",
)


def run_tests_parser() -> None:
    """Test parsing independently of polymer growth."""
    template, rules = parse_input(TEST_DATA)
    assert template == "NNCB"
    assert len(rules) == 16
    assert rules["CH"] == "B"
    assert rules["CN"] == "C"
    assert parse_input("AB\n\nAB -> C\nBA -> D\n") == (
        "AB", {"AB": "C", "BA": "D"}
    )
    assert parse_input("A\n") == ("A", {})


def run_tests_insert_elements() -> None:
    """Test official intermediate states and synthetic edge cases."""
    _, rules = parse_input(TEST_DATA)
    for before, after in pairwise(TEST_POLYMERS):
        assert insert_elements(before, rules) == after

    # Synthetic: preserve endpoints and pair orientation.
    assert insert_elements("AB", {"AB": "C"}) == "ACB"
    assert insert_elements("BA", {"AB": "C"}) == "BA"
    # Synthetic: overlapping pairs and simultaneous insertion.
    assert insert_elements("AAA", {"AA": "B"}) == "ABABA"
    assert insert_elements("AB", {"AB": "C", "AC": "D"}) == "ACB"
    # Synthetic: single element and missing rules.
    assert insert_elements("A", rules) == "A"
    assert insert_elements("ABC", {}) == "ABC"
    assert insert_elements("ABC", {"BC": "D"}) == "ABDC"
    original = rules.copy()
    insert_elements("NNCB", rules)
    assert rules == original


def run_tests_grow_polymer() -> None:
    """Test repeated insertion against official intermediate states."""
    template, rules = parse_input(TEST_DATA)
    for steps, expected in enumerate(TEST_POLYMERS):
        assert grow_polymer(template, rules, steps) == expected
    polymer = grow_polymer(template, rules, PART_A_STEPS)
    assert len(polymer) == 3073
    assert Counter(polymer) == {"B": 1749, "C": 298, "H": 161, "N": 865}


def run_tests_score_polymer() -> None:
    """Test scoring with synthetic element frequencies."""
    assert score_polymer("A") == 0
    assert score_polymer("ABCD") == 0
    assert score_polymer("AAABB") == 1
    assert score_polymer("AAAAABC") == 4


def run_tests_A() -> None:
    """Test the Part A helpers and official answer."""
    run_tests_insert_elements()
    run_tests_grow_polymer()
    run_tests_score_polymer()
    assert solve_A(*parse_input(TEST_DATA)) == 1588


def run_tests_B() -> None:
    """Test the official Part B example."""
    assert solve_B(*parse_input(TEST_DATA)) == 2188189693529


def main() -> None:
    print("Advent of Code 2021-14")
    run_tests_parser()
    run_tests_insert_elements()
    run_tests_grow_polymer()
    run_tests_score_polymer()
    run_tests_A()
    run_tests_B()

    template, rules = load_input()
    print(f"Loaded {len(template)} elements and {len(rules)} insertion rules.")
    print(f"Part A: {solve_A(template, rules)}")
    print(f"Part B: {solve_B(template, rules)}")


if __name__ == "__main__":
    main()

### EOF ###