# Advent of Code - 2021 - Day 02
# Dive!

from pathlib import Path

type Instruction = tuple[str, int]


def parse_input(data: str) -> list[Instruction]:
    """Parse submarine movement instructions."""
    instructions: list[Instruction] = []

    for line in data.strip().splitlines():
        direction, distance = line.split()
        instructions.append((direction, int(distance)))

    return instructions


def load_input() -> list[Instruction]:
    """Load instructions from the puzzle directory."""
    return parse_input(Path(__file__).with_name("input.txt").read_text())


# Part A

def solve_A(data: list[Instruction]) -> int:
    """Calculate the product of final horizontal position and depth."""
    horiz, depth = 0, 0
    for move, dist in data:
        match move:
            case "forward":
                horiz += dist
            case "down":
                depth += dist # deeper
            case "up":
                depth -= dist # surface
            case _:
                raise ValueError(f"Unknown direction: {move}")
    return horiz * depth


# Part B

def solve_B(data: list[Instruction]) -> int:
    """Solve Part B: Calculate final position and depth using aim-based movement."""
    horiz, depth, aim = 0, 0, 0
    for move, dist in data:
        match move:
            case "forward":
                horiz += dist
                depth += dist * aim
            case "down":
                aim += dist
            case "up":
                aim -= dist
            case _:
                raise ValueError(f"Unknown direction: {move}")
    return horiz * depth

# Testing

TEST_DATA = """\
forward 5
down 5
forward 8
up 3
down 8
forward 2
"""


def run_tests_parser() -> None:
    """Test instruction parsing."""
    assert parse_input("") == []
    assert parse_input("forward 5") == [("forward", 5)]
    assert parse_input("down 12\nup 3") == [
        ("down", 12),
        ("up", 3),
    ]

    assert parse_input(TEST_DATA) == [
        ("forward", 5),
        ("down", 5),
        ("forward", 8),
        ("up", 3),
        ("down", 8),
        ("forward", 2),
    ]

    print("Parser tests passed.")


def run_tests_A() -> None:
    """Test Part A against official and synthetic examples."""
    # Official example
    assert solve_A(parse_input(TEST_DATA)) == 150

    # Synthetic edge cases
    assert solve_A([]) == 0
    assert solve_A([("forward", 5)]) == 0
    assert solve_A([("down", 5)]) == 0
    assert solve_A([("forward", 5), ("down", 3)]) == 15
    assert solve_A([("forward", 5), ("down", 3), ("up", 3)]) == 0
    assert solve_A([("forward", 2), ("forward", 3), ("down", 4)]) == 20

    print("Part A tests passed.")


def run_tests_B() -> None:
    """Test Part B against official and synthetic examples."""
    # Official example
    assert solve_B(parse_input(TEST_DATA)) == 900

    # Empty and single-instruction cases
    assert solve_B([]) == 0
    assert solve_B([("forward", 5)]) == 0
    assert solve_B([("down", 5)]) == 0
    assert solve_B([("up", 5)]) == 0

    # Aim affects subsequent forward movement
    assert solve_B(parse_input("down 3\nforward 5")) == 75

    # Aim does not retroactively affect depth
    assert solve_B(parse_input("forward 5\ndown 3")) == 0

    # Aim cancellation
    assert solve_B(parse_input("down 3\nup 3\nforward 5")) == 0

    # Multiple forward movements at constant aim
    assert solve_B(parse_input("down 2\nforward 3\nforward 4")) == 98

    # Changing aim between forward movements
    assert solve_B(parse_input("down 3\nforward 4\nup 2\nforward 2")) == 84

    # Changing aim without subsequent movement
    assert solve_B(parse_input("down 3\nforward 5\nup 3")) == 75

    print("Part B tests passed.")


def main() -> None:
    print("Advent of Code 2021-02")
    data = load_input()
    print(f"Loaded {len(data)} instructions.")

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