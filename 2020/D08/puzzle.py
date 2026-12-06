
# Advent of Code - 2020 - Day 8

from pathlib import Path

Instruction = tuple[str, int]

SHOW_WORK = False

def parse_program(data: str) -> list[Instruction]:
    """Parse boot code into operation and argument tuples."""
    instructions: list[Instruction] = []

    for line in data.strip().splitlines():
        operation, argument = line.split()
        instructions.append((operation, int(argument)))

    return instructions


def load_input() -> list[Instruction]:
    """Load the boot program from the input file."""
    data = Path(__file__).with_name("input.txt").read_text()
    return parse_program(data)


class BootComputer:
    """Simulate the handheld console's boot computer."""

    def __init__(self, instructions: list[Instruction]) -> None:
        self._instructions = instructions.copy()
        self.reset()

    def reset(self) -> None:
        """Reset the computer without changing its program."""
        self._accumulator: int = 0
        self._instruction_pointer: int = 0
        self._instruction_uses: list[int] = [
            0 for _ in self._instructions
        ]

    @property
    def accumulator(self) -> int:
        return self._accumulator

    @property
    def instruction_pointer(self) -> int:
        return self._instruction_pointer

    @property
    def instruction_uses(self) -> list[int]:
        return self._instruction_uses.copy()

    @property
    def instruction_count(self) -> int:
        return len(self._instructions)


    def step(self) -> None:
        """Execute one instruction and update computer state."""
        pointer = self._instruction_pointer

        if not 0 <= pointer < self.instruction_count:
            raise IndexError(f"Invalid instruction pointer: {pointer}")

        operation, argument = self._instructions[pointer]

        if operation == "nop":
            self._instruction_pointer += 1

        elif operation == "acc":
            self._accumulator += argument
            self._instruction_pointer += 1

        elif operation == "jmp":
            self._instruction_pointer += argument

        else:
            raise ValueError(f"Unknown operation: {operation!r}")

        self._instruction_uses[pointer] += 1


    def run(self) -> int:
        """Run until an instruction repeats or the pointer leaves the program.
                Return the accumulator immediately before that execution."""
        # Part A solution
        while (
            0 <= self._instruction_pointer < self.instruction_count
            and self._instruction_uses[self._instruction_pointer] == 0
        ):
            self.step()

        return self.accumulator

    @property
    def terminated(self) -> bool:
        """Return whether the program terminated normally."""
        return self._instruction_pointer == self.instruction_count

    def change_instruction(
        self, index: int, instruction: Instruction
    ) -> None:
        """Replace a single instruction in the program."""
        if not 0 <= index < self.instruction_count:
            raise IndexError(f"Invalid instruction index: {index}")

        self._instructions[index] = instruction

    def heal(self) -> bool:
        """Repair the program by swapping exactly one JMP or NOP."""

        # Inspection
        jmps = sum(op == "jmp" for op, _ in self._instructions)
        nops = sum(op == "nop" for op, _ in self._instructions)

        if SHOW_WORK: print(
            f"I found {jmps} JMPs and {nops} NOPs "
            "in the instructions."
        )

        replacements = {
            "jmp": "nop",
            "nop": "jmp",
        }

        for index, original in enumerate(self._instructions):
            operation, argument = original

            # ACC instructions cannot be changed
            if operation not in replacements:
                continue

            replacement = (replacements[operation], argument)

            # Apply the experimental correction
            self.change_instruction(index, replacement)
            self.reset()
            self.run()

            # Check whether the correction worked
            if self.terminated:
                if SHOW_WORK: print(
                    f"Corrected instruction {index}: "
                    f"{original} -> {replacement}"
                )
                self.reset()
                return True

            # Unsuccessful correction: restore original
            self.change_instruction(index, original)

        # No successful correction found
        self.reset()
        return False

# Part A
def get_accumulator_before_loop(
    instructions: list[Instruction]
) -> int:
    """Return the accumulator before the program repeats."""
    computer = BootComputer(instructions)
    return computer.run()


# Part B
def get_accumulator_after_repair(
    instructions: list[Instruction]
) -> int:
    """Repair the boot program and return its final accumulator."""
    computer = BootComputer(instructions)

    if not computer.heal():
        raise RuntimeError("Unable to repair boot program.")

    return computer.run()

# Testing

TEST_DATA = """nop +0
acc +1
jmp +4
acc +3
jmp -3
acc -99
acc +1
jmp -4
acc +6"""


def run_tests_computer() -> None:
    """Test the parser and individual computer operations."""

    # Parser tests
    instructions = parse_program(TEST_DATA)

    assert len(instructions) == 9
    assert instructions[0] == ("nop", 0)
    assert instructions[2] == ("jmp", 4)
    assert instructions[5] == ("acc", -99)

    # Initialization tests
    computer = BootComputer(instructions)

    assert computer.accumulator == 0
    assert computer.instruction_pointer == 0
    assert computer.instruction_uses == [0] * 9

    # NOP test
    computer = BootComputer([("nop", 99)])
    computer.step()

    assert computer.accumulator == 0
    assert computer.instruction_pointer == 1
    assert computer.instruction_uses == [1]

    # ACC tests
    computer = BootComputer([
        ("acc", 5),
        ("acc", -3),
    ])

    computer.step()
    assert computer.accumulator == 5
    assert computer.instruction_pointer == 1

    computer.step()
    assert computer.accumulator == 2
    assert computer.instruction_pointer == 2
    assert computer.instruction_uses == [1, 1]

    # JMP tests
    computer = BootComputer([
        ("jmp", 2),
        ("acc", 99),
        ("jmp", -2),
    ])

    computer.step()
    assert computer.instruction_pointer == 2

    computer.step()
    assert computer.instruction_pointer == 0
    assert computer.accumulator == 0
    assert computer.instruction_uses == [1, 0, 1]

    # Repeated instruction tracking
    computer.step()
    assert computer.instruction_uses == [2, 0, 1]

    # Reset tests
    computer.reset()

    assert computer.accumulator == 0
    assert computer.instruction_pointer == 0
    assert computer.instruction_uses == [0, 0, 0]
    assert computer.instruction_count == 3

    print("Computer tests passed!")


def run_tests_A() -> None:
    """Test Part A against the official puzzle example."""
    instructions = parse_program(TEST_DATA)

    actual = get_accumulator_before_loop(instructions)

    assert actual == 5, (
        f"Expected accumulator of 5, got {actual}"
    )

    # Immediate infinite loop
    assert get_accumulator_before_loop([
        ("jmp", 0),
    ]) == 0

    # Loop after changing the accumulator
    assert get_accumulator_before_loop([
        ("acc", 10),
        ("jmp", -1),
    ]) == 10

    print("All Part A tests passed!")


def run_tests_B() -> None:
    """Test program modification and automatic repair."""

    instructions = parse_program(TEST_DATA)

    # Manual correction of the official example
    computer = BootComputer(instructions)
    computer.change_instruction(7, ("nop", -4))

    assert computer.run() == 8
    assert computer.terminated

    # Ensure the original program was not modified
    assert instructions[7] == ("jmp", -4)

    # Automatic correction of the official example
    computer = BootComputer(instructions)

    assert computer.heal()
    assert computer.accumulator == 0
    assert computer.instruction_pointer == 0
    assert computer.instruction_uses == [0] * 9

    assert computer.run() == 8
    assert computer.terminated

    # JMP -> NOP correction
    computer = BootComputer([
        ("acc", 10),
        ("jmp", -1),
    ])

    assert computer.heal()
    assert computer.run() == 10
    assert computer.terminated

    # NOP -> JMP correction
    computer = BootComputer([
        ("nop", 3),
        ("jmp", 0),
        ("jmp", 0),
        ("acc", 7),
    ])

    assert computer.heal()
    assert computer.run() == 7
    assert computer.terminated

    # No single-instruction repair is possible
    computer = BootComputer([
        ("jmp", 0),
        ("jmp", 0),
    ])

    assert not computer.heal()

    # Verify unsuccessful changes were rolled back
    assert computer.run() == 0
    assert computer.instruction_pointer == 0
    assert not computer.terminated

    # Overshooting the program is not normal termination
    computer = BootComputer([("jmp", 5)])

    computer.run()
    assert not computer.terminated

    # Negative instruction pointer is not normal termination
    computer = BootComputer([("jmp", -1)])

    computer.run()
    assert not computer.terminated

    # Test the Part B wrapper
    assert get_accumulator_after_repair(instructions) == 8

    print("All Part B tests passed!")


def main() -> None:
    print("Advent of Code 2020-D08")

    instructions = load_input()
    print(f"Loaded {len(instructions)} instructions.")

    run_tests_computer()

    # Part A
    run_tests_A()
    reportA = get_accumulator_before_loop(instructions)
    print(f"Accumulator for part A: {reportA}")

    # Part B
    run_tests_B()
    computer = BootComputer(instructions)
    computer.heal()
    output = computer.run()
    print("I corrected the program; it now ends with:", output)

    #reportB = get_accumulator_after_repair(instructions)
    #print(f"Accumulator for part B: {reportB}")


if __name__ == "__main__":
    main()

### EOF ###