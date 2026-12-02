# Advent of Code 2026 - Day 2

from pathlib import Path
from itertools import cycle

SEQUENCE = "roygbv"

def load_input():
    """
    Load the input program from the 'input.txt' file.

    :return: A string representing the robot's movement program.
    """
    # use a path relative to the current file's directory to locate the input file
    input_file_path = Path(__file__).parent / "input.txt"
    with open(input_file_path) as f:
        return f.read().strip()

def load_input2() -> str:
    return Path(__file__).with_name("input.txt").read_text().strip()

def count_robot_pacing(program):
    """
    Count the number of steps the robot takes based on the given program.

    :param program: A string representing the robot's movement program.
    :return: The total number of steps taken by the robot.
    """
    robot_walk = enumerate(cycle(SEQUENCE))

    x, footing = next(robot_walk)  # Initialize footing to the first color in the sequence
    #print(f"Starting robot walk, initial footing: {footing}, counter: {x}")
    for waypoint in program:
        if waypoint not in SEQUENCE:
            raise ValueError(f"Invalid waypoint '{waypoint}' in program. Must be one of {', '.join(SEQUENCE)}.")
        x, footing = next(robot_walk) # Always advance at least one step, proceed even if waypoint is the same as current footing
        while footing != waypoint:
            x, footing = next(robot_walk)
        #print(f"Waypoint '{waypoint}' reached, footing: {footing}, counter: {x}, total steps: {total_steps}")
    return x  # Return the total number of steps taken by the robot

def count_robot_pacing2(program: str) -> int:
    """Return the distance traveled by the robot, starting at red."""
    robot_walk = enumerate(cycle(SEQUENCE))
    distance, footing = next(robot_walk)

    for waypoint in program:
        if waypoint not in SEQUENCE:
            raise ValueError(f"Invalid waypoint: {waypoint!r}")

        distance, footing = next(robot_walk)

        while footing != waypoint:
            distance, footing = next(robot_walk)

    return distance

def count_robot_pacing3(program: str) -> int:
    robot_walk = enumerate(cycle(SEQUENCE))
    distance, _ = next(robot_walk) # Start on red, distance = 0

    for waypoint in program:
        if waypoint not in SEQUENCE:
            raise ValueError(f"Invalid waypoint: {waypoint!r}")

        for distance, footing in robot_walk:
            if footing == waypoint:
                break

    return distance


def run_tests1():
    test_cases = [
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ]
    for program, expected_distance in test_cases:
        actual_distance = count_robot_pacing(program)
        actual_distance2 = count_robot_pacing2(program)
        actual_distance3 = count_robot_pacing3(program)
        if actual_distance == expected_distance and actual_distance2 == expected_distance and actual_distance3 == expected_distance:
            #print(f"Test passed for program '{program}': {actual_distance}")
            pass
        else:
            print(f"Test failed for program '{program}': expected {expected_distance}, got {actual_distance} or {actual_distance2} or {actual_distance3}")


# Part B: Maximize the number of steps the robot takes based on the given program
def distance_to_next_color(current_color, target_color):
    """
    Calculate the distance to the next occurrence of the target color in the SEQUENCE.

    :param current_color: The current color of the robot.
    :param target_color: The target color to reach.
    :return: The distance to the next occurrence of the target color.
    """
    if current_color not in SEQUENCE or target_color not in SEQUENCE:
        raise ValueError(f"Invalid colors: {current_color}, {target_color}. Must be one of {', '.join(SEQUENCE)}.")

    current_index = SEQUENCE.index(current_color)
    target_index = SEQUENCE.index(target_color)

    # Calculate distance considering wrap-around, and always move forward in the sequence
    distance = (target_index - current_index - 1) % len(SEQUENCE) + 1
    return distance

def maximize_robot_steps(program):
    """
    Maximize the number of steps the robot takes based on the given program.

    :param program: A string representing the robot's movement program.
    :return: The maximized total number of steps taken by the robot.
    """
    # SEQUENCE = "roygbv"
    route = list(program)
    current_color = "r"  # Start on red
    distance_traveled = 0
    while route:
        next_waypoint = max(route, key=lambda color: distance_to_next_color(current_color, color))
        distance_traveled += distance_to_next_color(current_color, next_waypoint)
        route.remove(next_waypoint)
        current_color = next_waypoint
    return distance_traveled




    # Eh,
    route = sorted(program, key=lambda x: SEQUENCE.index(x))
    while route:
        current_color = route[0]
        next_color = route[1] if len(route) > 1 else None
        if next_color:
            distance = distance_to_next_color(current_color, next_color)
            #print(f"Current color: {current_color}, Next color: {next_color}, Distance: {distance}")
        else:
            # If there's no next color, we can only move to the next color in the sequence
            distance = distance_to_next_color(current_color, SEQUENCE[(SEQUENCE.index(current_color) + 1) % len(SEQUENCE)])
            #print(f"Current color: {current_color}, No next color, Distance to next in sequence: {distance}")
        route.pop(0)  # Remove the current color from the route
    return count_robot_pacing(route)

def maximize_robot_steps2(program):
    from collections import Counter
    color_counts = Counter(program)
    current_color = "r"  # Start on red
    distance_traveled = 0
    while sum(color_counts.values()) > 0:
        # Find the next color that maximizes the distance
        next_color = max(color_counts, key=lambda color: distance_to_next_color(current_color, color))
        target = max(
            (i for i, color in enumerate(SEQUENCE) if color_counts[color] > 0),
            key=lambda i: distance_to_next_color(current_color, SEQUENCE[i])
        )
        next_leap = max(
            (color for color in color_counts if color_counts[color] > 0),
            key=lambda color: distance_to_next_color(current_color, color)
        )
        assert SEQUENCE[target] == next_color == next_leap, f"Expected next color {next_color!r}, but got {SEQUENCE[target]!r} and {next_leap!r}"
        distance_traveled += distance_to_next_color(current_color, next_color)
        color_counts[next_color] -= 1
        if color_counts[next_color] == 0:
            del color_counts[next_color]
        current_color = next_color
    #print(color_counts)
    return distance_traveled


def maximize_robot_steps3(program: str) -> int:
    """Return the distance traveled using greedy waypoint selection."""
    from collections import Counter
    color_counts = Counter(program)
    current_color = "r"
    distance_traveled = 0

    while color_counts:
        next_color = max(
            color_counts,
            key=lambda color: distance_to_next_color(
                current_color, color
            )
        )

        distance_traveled += distance_to_next_color(
            current_color, next_color
        )

        color_counts[next_color] -= 1

        if color_counts[next_color] == 0:
            del color_counts[next_color]

        current_color = next_color

    return distance_traveled

def maximize_robot_steps4(program: str) -> int:
    """Return the distance traveled using greedy waypoint selection."""
    from collections import Counter
    color_counts = Counter(program)
    current_color = "r"
    distance_traveled = 0

    while color_counts:
        next_color = max(
            color_counts,
            key=lambda color: distance_to_next_color(
                current_color, color
            )
        )

        count = color_counts.pop(next_color)

        distance_traveled += distance_to_next_color(
            current_color, next_color
        )
        distance_traveled += (count - 1) * len(SEQUENCE)

        current_color = next_color

    return distance_traveled

def run_tests():
    test_cases = [
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
        ("", 0),
        ("r", 6),
        ("o", 1),
        ("rr", 12),
    ]

    for program, expected in test_cases:
        actual = count_robot_pacing(program)

        assert actual == expected, (
            f"{program!r}: expected {expected!r}, got {actual!r}"
        )
        #maximized = maximize_robot_steps(program)

    assert distance_to_next_color("r", "r") == 6
    assert distance_to_next_color("r", "o") == 1
    assert distance_to_next_color("o", "r") == 5
    assert distance_to_next_color("v", "r") == 1

    print(f"All {len(test_cases)+4} tests passed.")

def run_tests_part_b():
    test_cases = [
        ("rybryb", 32),
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
        ("", 0),
        ("r", 6),
        ("rr", 12),
        ("vvvvvv", 35),
    ]

    for program, expected in test_cases:
        for solver in (
            maximize_robot_steps,
            maximize_robot_steps2,
            maximize_robot_steps3,
            maximize_robot_steps4
        ):
            actual = solver(program)

            assert actual == expected, (
                f"{solver.__name__}({program!r}): "
                f"expected {expected}, got {actual}"
            )

    print("All Part B tests passed.")

if __name__ == "__main__":
    print("Advent of Code 2026 - Day 2")
    program = load_input()
    #program = "obbvbroygbv"*10  # Example program for testing
    print(f"Loaded robot's program, length: {len(program)}")
    run_tests()
    run_tests_part_b()

    # Part A: Count the number of steps the robot takes based on the input program
    total_steps = count_robot_pacing(program)
    print(f"Part A: Total steps taken by the robot: {total_steps}")

    # Part B: Count the maximized number of steps the robot takes based on the input program
    expanded_steps = maximize_robot_steps4(program)
    print(f"Part B: Maximized steps taken by the robot: {expanded_steps}")
### EOF ###