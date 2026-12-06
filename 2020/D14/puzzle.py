# Advent of Code - 2020 - Day 14
# Docking Data

from pathlib import Path
from typing import Self


# Constants and type aliases

MASK_LENGTH = 36
MASK_COMMAND = "mask"
MEMORY_COMMAND = "mem"

Instruction = tuple[str, str | int, int | None]
Program = list[Instruction]


def parse_input(data: str) -> Program:
    """Parse the docking computer's instructions."""
    instructions: Program = []

    for line in data.strip().splitlines():
        command, value = line.split(" = ")

        if command == MASK_COMMAND:
            instructions.append((MASK_COMMAND, value, None))

        elif command.startswith("mem["):
            address = int(command[4:-1])
            instructions.append((MEMORY_COMMAND, address, int(value)))

        else:
            raise ValueError(f"Unknown command: {command!r}")

    return instructions


def load_input() -> Program:
    """Load the initialization program from input.txt."""
    return parse_input(
        Path(__file__).with_name("input.txt").read_text()
    )


class DockingComputer:
    """A computer that executes a masked initialization program."""

    def __init__(self, program: Program) -> None:
        self._instructions = iter(program)
        self._memory: dict[int, int] = {}
        self._set_mask("X" * MASK_LENGTH)

    @property
    def memory(self) -> dict[int, int]:
        """Return a copy of the computer's memory."""
        return self._memory.copy()

    @property
    def mask(self) -> str:
        """Return the current bitmask."""
        return self._mask

    def _set_mask(self, mask: str) -> None:
        """Update the current bitmask and precompute integer masks."""
        self._mask: str = mask
        self._and_mask: int = int(mask.replace("X", "1"), 2)
        self._or_mask: int = int(mask.replace("X", "0"), 2)

    def _apply_mask(self, value: int) -> int:
        """Apply the current bitmask to a value."""
        # Convert to bits
        # Apply the mask
        # Return the composite value
        return (value & self._and_mask) | self._or_mask

    def _write_memory(self, address: int, value: int) -> None:
        """Write a masked value to a memory address."""
        self._memory[address] = self._apply_mask(value)

    def _next_instruction(self) -> bool:
        """Execute the next instruction, returning False when exhausted."""
        instruction = next(self._instructions, None)

        if instruction is None:
            return False # end of instructions

        command, operand, value = instruction

        # Dispatch the instruction to the appropriate method.
        if command == MASK_COMMAND:
            self._set_mask(mask=str(operand))
        elif command == MEMORY_COMMAND:
            self._write_memory(int(operand), int(value))
        else:
            raise NotImplementedError #, "Unknown instruction"

        return True # keep going

    def run(self) -> Self:
        """Execute all remaining instructions."""
        while self._next_instruction():
            pass

        return self

    def sum_memory(self) -> int:
        """Return the sum of all stored memory values."""
        return sum(self._memory.values())


# Part A

def solve_A(program: Program) -> int:
    """Calculate the sum of memory after initialization."""
    return DockingComputer(program).run().sum_memory()


# Part B

class DockingComputerB(DockingComputer):
    """A docking computer using version 2 address decoding."""

    def _decode_addresses(self, address: int) -> list[int]:
        """Generate all memory addresses produced by the current mask."""
        # Apply static bits: force 1s, preserve everything else.
        addresses = [address | self._or_mask]

        # Bifurcate each floating bit.
        for position, char in enumerate(reversed(self.mask)):
            if char != "X":
                continue

            bit = 1 << position
            expanded: list[int] = []

            for candidate in addresses:
                expanded.append(candidate & ~bit)
                expanded.append(candidate | bit)

            # Replace list with update
            addresses = expanded

        return addresses
        # or
        addresses = [
            variant
            for candidate in addresses
            for variant in (candidate & ~bit, candidate | bit)
        ]


    def _write_memory(self, address: int, value: int) -> None:
        """Write a value to all decoded memory addresses."""
        for cell in self._decode_addresses(address):
            self._memory[cell] = value


def solve_B(program: Program) -> int:
    """Calculate the sum of memory using version 2 decoding."""
    return DockingComputerB(program).run().sum_memory()


# Testing

TEST_MASK = "XXXXXXXXXXXXXXXXXXXXXXXXXXXXX1XXXX0X"

TEST_DATA = """\
mask = XXXXXXXXXXXXXXXXXXXXXXXXXXXXX1XXXX0X
mem[8] = 11
mem[7] = 101
mem[8] = 0
"""


def test_parser() -> None:
    """Test initialization program parsing."""
    assert parse_input(TEST_DATA) == [
        ("mask", TEST_MASK, None),
        ("mem", 8, 11),
        ("mem", 7, 101),
        ("mem", 8, 0),
    ]

    assert parse_input("") == []


def test_mask() -> None:
    """Test bitmask application independently."""
    computer = DockingComputer([])
    computer._set_mask(TEST_MASK)

    # Official examples
    assert computer._apply_mask(11) == 73
    assert computer._apply_mask(101) == 101
    assert computer._apply_mask(0) == 64

    # Synthetic edge cases
    computer._set_mask("X" * MASK_LENGTH)
    assert computer._apply_mask(12345) == 12345

    computer._set_mask("0" * MASK_LENGTH)
    assert computer._apply_mask(12345) == 0

    computer._set_mask("1" * MASK_LENGTH)
    assert computer._apply_mask(0) == 2**36 - 1


def test_memory() -> None:
    """Test memory writes and overwrites."""
    computer = DockingComputer([])
    computer._set_mask(TEST_MASK)

    computer._write_memory(8, 11)
    assert computer.memory == {8: 73}

    computer._write_memory(7, 101)
    assert computer.memory == {8: 73, 7: 101}

    computer._write_memory(8, 0)
    assert computer.memory == {8: 64, 7: 101}

    assert computer.sum_memory() == 165


def run_tests_A() -> None:
    """Test Part A against the official example."""
    test_mask(); print("1...",end="")
    test_memory(); print("2...",end="")

    computer = DockingComputer(parse_input(TEST_DATA)).run()

    assert computer.memory == {8: 64, 7: 101}
    assert solve_A(parse_input(TEST_DATA)) == 165

    print("Part A tests passed!")


TEST_DATA_B = """\
mask = 000000000000000000000000000000X1001X
mem[42] = 100
mask = 00000000000000000000000000000000X0XX
mem[26] = 1
"""


def test_decode_addresses() -> None:
    """Test floating address decoding."""
    computer = DockingComputerB([])

    # Official examples
    computer._set_mask("000000000000000000000000000000X1001X")
    assert sorted(computer._decode_addresses(42)) == [
        26, 27, 58, 59
    ]

    computer._set_mask("00000000000000000000000000000000X0XX")
    assert sorted(computer._decode_addresses(26)) == [
        16, 17, 18, 19, 24, 25, 26, 27
    ]

    # No floating bits
    computer._set_mask("0" * MASK_LENGTH)
    assert computer._decode_addresses(42) == [42]

    computer._set_mask("1" * MASK_LENGTH)
    assert computer._decode_addresses(0) == [2**36 - 1]

    # Single floating bit
    computer._set_mask("0" * 35 + "X")
    assert sorted(computer._decode_addresses(0)) == [0, 1]


def test_memory_B() -> None:
    """Test decoded memory writes and overwrites."""
    computer = DockingComputerB([])

    computer._set_mask("000000000000000000000000000000X1001X")
    computer._write_memory(42, 100)

    assert computer.memory == {
        26: 100,
        27: 100,
        58: 100,
        59: 100,
    }

    computer._set_mask("00000000000000000000000000000000X0XX")
    computer._write_memory(26, 1)

    assert len(computer.memory) == 10
    assert computer.sum_memory() == 208


def run_tests_B() -> None:
    """Test Part B against the official example."""
    test_decode_addresses()
    test_memory_B()

    assert solve_B(parse_input(TEST_DATA_B)) == 208

    print("Part B tests passed!")


def main() -> None:
    print("Advent of Code 2020-14")

    test_parser()
    print("Parser tests passed!")

    program = load_input()
    print(f"Loaded {len(program)} instructions.")

    # Part A
    run_tests_A()
    reportA = solve_A(program)
    print(f"Part A: {reportA}")

    # Part B
    run_tests_B()
    reportB = solve_B(program)
    print(f"Part B: {reportB}")

if __name__ == "__main__":
    main()

### EOF ###