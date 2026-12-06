# Advent of Code - 2020 - Day 13
# Shuttle Search

from pathlib import Path
from math import lcm

# Constants and type aliases

OUT_OF_SERVICE = "x"

Schedule = list[int | None]
BusData = tuple[int, Schedule]


def parse_input(data: str) -> BusData:
    """Parse the earliest timestamp and bus schedule."""
    timestamp, schedule = data.strip().splitlines()

    buses: Schedule = [
        None if bus == OUT_OF_SERVICE else int(bus)
        for bus in schedule.split(",")
    ]

    return int(timestamp), buses


def load_input() -> BusData:
    """Load the bus schedule from input.txt."""
    return parse_input(
        Path(__file__).with_name("input.txt").read_text()
    )


# Part A

def get_active_buses(schedule: Schedule) -> list[int]:
    """Return the IDs of all buses currently in service."""
    return [bus for bus in schedule if bus is not None]


def get_next_departure(timestamp: int, bus_id: int) -> int:
    """Return the first departure at or after the timestamp."""
    #print(f"Starting at {timestamp}, bus {bus_id}")
    return timestamp + (-timestamp % bus_id)
    # or
    quo, rem = divmod(timestamp, bus_id)

    if rem == 0:
        return timestamp

    return (quo + 1) * bus_id


def solve_A(data: BusData) -> int:
    """Find the earliest available bus and calculate the answer."""
    timestamp, schedule = data
    buses = get_active_buses(schedule)

    departure, first_bus_id = min(
        (get_next_departure(timestamp, bus), bus)
        for bus in buses
    )
    wait_time = departure - timestamp
    return first_bus_id * wait_time


def solve_B(data: BusData) -> int:
    """Find the earliest timestamp aligning all bus departures."""
    # Goal: (timestamp + offset) % bus == 0
    _, schedule = data

    timestamp = 0
    step = 1

    for offset, bus in enumerate(schedule):
        if bus is None:
            continue

        # Find the next alignment.
        while (timestamp + offset) % bus != 0:
            timestamp += step

        # Preserve all alignments found so far.
        step = lcm(step, bus)

    return timestamp


# Testing

TEST_DATA = """\
939
7,13,x,x,59,x,31,19
"""


def test_parser() -> None:
    """Test input parsing and active bus extraction."""
    timestamp, schedule = parse_input(TEST_DATA)

    assert timestamp == 939
    assert schedule == [7, 13, None, None, 59, None, 31, 19]
    assert get_active_buses(schedule) == [7, 13, 59, 31, 19]


def test_next_departure() -> None:
    """Test departure calculations and boundary conditions."""
    assert get_next_departure(10, 7) == 14
    assert get_next_departure(14, 7) == 14
    assert get_next_departure(15, 7) == 21
    assert get_next_departure(0, 7) == 0
    assert get_next_departure(939, 59) == 944


def run_tests_A() -> None:
    """Test Part A against the official example."""
    test_next_departure()
    assert solve_A(parse_input(TEST_DATA)) == 295

    print("Part A tests passed!")

def run_tests_B() -> None:
    """Test Part B against the official examples."""
    assert solve_B(parse_input(TEST_DATA)) == 1068781

    assert solve_B(parse_input("0\n17,x,13,19")) == 3417
    assert solve_B(parse_input("0\n67,7,59,61")) == 754018
    assert solve_B(parse_input("0\n67,x,7,59,61")) == 779210
    assert solve_B(parse_input("0\n67,7,x,59,61")) == 1261476
    assert solve_B(parse_input("0\n1789,37,47,1889")) == 1202161486

    print("Part B tests passed!")


def main() -> None:
    print("Advent of Code 2020-13")

    test_parser()
    print("Parser tests passed!")

    data = load_input()
    timestamp, schedule = data

    print(f"Earliest timestamp: {timestamp}")
    print(f"Active buses: {len(get_active_buses(schedule))}")

    # Part A
    run_tests_A()
    reportA = solve_A(data)
    assert reportA < 1008720, "Too high"
    assert reportA > 3268, "Too low"
    print(f"Part A: {reportA}")

    # Part B
    run_tests_B()
    reportB = solve_B(data)
    print(f"Part B: {reportB}")


if __name__ == "__main__":
    main()

### EOF ###