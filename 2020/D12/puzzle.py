# Advent of Code - 2020 - Day 12
# Rain Risk

from typing import Self
from pathlib import Path


# Constants and type aliases

Instruction = tuple[str, int]


def parse_input(data: str) -> list[Instruction]:
    """Parse the navigation instructions."""
    instructions: list[Instruction] = []

    for line in data.strip().splitlines():
        action = line[0]
        value = int(line[1:])
        instructions.append((action, value))

    return instructions


def load_input() -> list[Instruction]:
    """Load navigation instructions from input.txt."""
    return parse_input(
        Path(__file__).with_name("input.txt").read_text()
    )

CARDINAL_DIRECTIONS: dict[str, int] = {
    "N": 0,
    "E": 90,
    "S": 180,
    "W": 270,
}

CARDINAL_VECTORS: dict[str, tuple[int, int]] = {
    "N": (0, -1),
    "E": (1, 0),
    "S": (0, 1),
    "W": (-1, 0),
}

ROTATION_DIRECTIONS: dict[str, int] = {
    "L": -1,
    "R": 1,
}

STARTING_HEADING = "E"
MOVE_FORWARD = "F"

class Vehicle:
    """A vehicle that follows navigation instructions."""

    def __init__(self, instructions: list[Instruction]) -> None:
        self._x: int = 0
        self._y: int = 0
        self._heading: int = CARDINAL_DIRECTIONS[STARTING_HEADING]
        self._instructions = iter(instructions)

    @property
    def location(self) -> tuple[int, int]:
        """Return the vehicle's current location."""
        return self._x, self._y

    def _forward(self, distance: int) -> None:
        """Move the vehicle along its current heading."""
        match self._heading:
            case 0:
                self._y -= distance
            case 90:
                self._x += distance
            case 180:
                self._y += distance
            case 270:
                self._x -= distance
            case _:
                raise ValueError(f"Invalid heading: {self._heading}")

    def _shift_location(self, dx: int = 0, dy: int = 0) -> None:
        self._x += dx
        self._y += dy

    def _set_heading(self, heading_key: str) -> None:
        """Set the vehicle's cardinal heading."""
        if heading_key not in CARDINAL_DIRECTIONS:
            raise ValueError(f"I can't face {heading_key!r}.")

        self._heading = CARDINAL_DIRECTIONS[heading_key]

    def _rotate(self, degrees: int) -> None:
        """Rotate clockwise by a signed number of degrees."""
        self._heading = (self._heading + degrees) % 360

    def _next_instruction(self) -> bool:
        """Execute the next instruction, returning False when exhausted."""
        instruction = next(self._instructions, None)

        if instruction is None:
            return False # and we're done

        action, value = instruction
        # Adjust location and/or heading accordingly.
        if action in CARDINAL_VECTORS:
            dx, dy = CARDINAL_VECTORS[action]
            self._shift_location(dx * value, dy * value)

        elif action in ROTATION_DIRECTIONS:
            self._rotate(ROTATION_DIRECTIONS[action] * value)

        elif action == MOVE_FORWARD:
            self._forward(distance=value)

        else:
            raise ValueError(f"Unknown instruction: {action!r}")

        return True  # on we go

    def travel(self) -> Self: # "Vehicle":
        """Execute all remaining navigation instructions."""
        while self._next_instruction():
            pass

        return self

# Part A

def solve_A(instructions: list[Instruction]) -> int:
    """Calculate the ship's final Manhattan distance."""
    ship = Vehicle(instructions)
    ship.travel()
    x, y = ship.location
    return abs(x) + abs(y)


# Part B
# The waypoint starts 10 units east and 1 unit north relative to the ship
STARTING_WAYPOINT = (10, -1)

class LeapFrog(Vehicle):
    """A vehicle that follows an adjustable waypoint."""

    def __init__(self, instructions: list[Instruction]) -> None:
        super().__init__(instructions=instructions)
        self._the_waypoint = STARTING_WAYPOINT
        #self._heading = None # Break part A so you definitely use pt B

    @property
    def waypoint(self) -> tuple[int, int]:
        """Return the waypoint relative to the vehicle."""
        return self._the_waypoint
    
    def _set_heading(self, heading_key: str) -> None:
        raise NotImplementedError("LeapFrog does not use cardinal headings.")

    
    def _leap(self, times: int) -> None:
        """Move to the waypoint however many times."""
        dx, dy = self.waypoint
        self._shift_location(dx * times, dy * times)


    def _shift_waypoint_int(self, heading: int, distance: int) -> None:
        """Shift the waypoint in a cardinal direction."""
        x, y = self.waypoint

        match heading:
            case 0:
                y -= distance
            case 90:
                x += distance
            case 180:
                y += distance
            case 270:
                x -= distance
            case _:
                raise ValueError(f"Invalid heading: {heading!r}")

        self._the_waypoint = (x, y)


    def _shift_waypoint(self, direction: str, distance: int) -> None:
        """Shift the waypoint in a cardinal direction."""
        x, y = self.waypoint
        dx, dy = CARDINAL_VECTORS[direction]

        self._the_waypoint = (x + dx * distance, y + dy * distance)

    def _rotate_waypoint(self, rotation: int) -> None:
        """Rotate the waypoint clockwise by signed degrees."""
        if rotation % 90 != 0:
            raise ValueError(f"Invalid rotation: {rotation}")

        turns = (rotation % 360) // 90
        x, y = self.waypoint

        for _ in range(turns):
            x, y = -y, x

        self._the_waypoint = (x, y)


    def _next_instruction(self) -> bool:
        """Execute the next instruction, returning False when exhausted."""
        instruction = next(self._instructions, None)

        if instruction is None:
            return False # and we're done

        action, value = instruction
        # Adjust location and/or heading accordingly.
        if action in CARDINAL_VECTORS:
            self._shift_waypoint(action, value)

        elif action in ROTATION_DIRECTIONS:
            self._rotate_waypoint(ROTATION_DIRECTIONS[action] * value)

        elif action == MOVE_FORWARD:
            self._leap(times=value)

        else:
            raise ValueError(f"Unknown instruction: {action!r}")

        return True  # on we go

    def travel(self) -> Self:
        raise NotImplementedError("Frogs don't travel the same way.")
        return super().travel()
    
    def navigate(self) -> Self:
        """Execute all remaining navigation instructions."""
        while self._next_instruction():
            pass

        return self


def solve_B(instructions: list[Instruction]) -> int:
    ship = LeapFrog(instructions)
    x, y = ship.navigate().location
    return abs(x) + abs(y)


# Testing

TEST_DATA = """\
F10
N3
F7
R90
F11
"""


def test_parser() -> None:
    """Test navigation instruction parsing."""
    assert parse_input(TEST_DATA) == [
        ("F", 10),
        ("N", 3),
        ("F", 7),
        ("R", 90),
        ("F", 11),
    ]

    assert parse_input("L180") == [("L", 180)]
    assert parse_input("S12\nW5") == [("S", 12), ("W", 5)]
    assert parse_input("") == []


def run_tests_A() -> None:
    """Test Part A against example and individual instructions."""

    # Cardinal movement preserves heading
    assert Vehicle([("N", 3), ("F", 10)]).travel().location == (10, -3)

    # Rotations greater than 90 degrees
    assert Vehicle([("R", 180), ("F", 10)]).travel().location == (-10, 0)
    assert Vehicle([("L", 270), ("F", 10)]).travel().location == (0, 10)

    assert solve_A(parse_input(TEST_DATA)) == 25

    # Individual movements
    assert solve_A(parse_input("N10")) == 10
    assert solve_A(parse_input("S10")) == 10
    assert solve_A(parse_input("E10")) == 10
    assert solve_A(parse_input("W10")) == 10
    assert solve_A(parse_input("F10")) == 10

    # Rotation without movement
    assert solve_A(parse_input("R90")) == 0
    assert solve_A(parse_input("L180")) == 0

    # Opposing movements
    assert solve_A(parse_input("N10\nS10")) == 0
    assert solve_A(parse_input("E10\nW10")) == 0

    # No instructions
    assert solve_A([]) == 0

    print("Part A tests passed!")


def test_waypoint() -> None:
    ship = LeapFrog([])

    assert ship.waypoint == (10, -1)

    ship._rotate_waypoint(90)
    assert ship.waypoint == (1, 10)

    ship._rotate_waypoint(-90)
    assert ship.waypoint == (10, -1)

    ship._rotate_waypoint(180)
    assert ship.waypoint == (-10, 1)

    ship._rotate_waypoint(180)
    assert ship.waypoint == STARTING_WAYPOINT

    ship._leap(3)
    assert ship.location == (30, -3)
    assert ship.waypoint == STARTING_WAYPOINT

    assert LeapFrog([]).waypoint == (10, -1)


def run_tests_B() -> None:
    """Test Part B against example and individual instructions."""
    test_waypoint()

    # tests are missing

    print("Part B tests passed.")

def main() -> None:
    print("Advent of Code 2020-12")

    test_parser()
    print("Parser tests passed!")

    instructions = load_input()
    print(f"Loaded {len(instructions)} instructions.")

    run_tests_A()
    reportA = solve_A(instructions)
    print(f"Part A: {reportA}")

    run_tests_B()
    reportB = solve_B(instructions)
    print(f"Part B: {reportB}")


if __name__ == "__main__":
    main()

### EOF ###