
# Advent of Code - 2020 - Day 15
# Rambunctious Recitation

from pathlib import Path
from collections import Counter

# Constants

TARGET_TURN_A = 2020
TEST_DATA = "0,3,6"
TARGET_TURN_B = 30_000_000

def parse_input(data: str) -> list[int]:
    """Parse comma-separated starting numbers."""
    return [int(number) for number in data.strip().split(",")]


def load_input() -> list[int]:
    """Load starting numbers from the puzzle directory."""
    return parse_input(
        Path(__file__).with_name("input.txt").read_text()
    )


# Part A

class CountingGameSimulator:
    def __init__(self, starting_nums: list[int]) -> None:
        self.starting_nums = starting_nums.copy()
        self.usage_count: Counter[int] = Counter()
        self.history: list[int] = []


    def _next_spoken(self) -> int:
        """Determine the next number spoken according to the game rules."""
        last_spoken = self.history[-1]

        # If spoken only once, the next number is zero.
        if self.usage_count[last_spoken] == 1:
            return 0

        # Find the two most recent occurrences.
        pos_latter = len(self.history) - 1

        for pos_former in range(pos_latter - 1, -1, -1):
            if self.history[pos_former] == last_spoken:
                return pos_latter - pos_former

        raise RuntimeError("History and usage count disagree.")


    def run_game(self, target_turn: int) -> int:
        """Play the memory game and return the number spoken at target_turn."""

        for each in self.starting_nums:
            self.history.append(each)
            self.usage_count[each] += 1

        while len(self.history) < target_turn:
            value = self._next_spoken()
            self.history.append(value)
            self.usage_count[value] += 1

        return self.history[target_turn - 1] # 0-index


# Part B

class CountingGameOptimizer:
    """A memory game using remembered turn positions."""

    def __init__(self, starting_nums: list[int]) -> None:
        """Initialize the game with its starting numbers."""
        if not starting_nums:
            raise ValueError("Starting numbers cannot be empty.")

        self.starting_nums: list[int] = starting_nums.copy()
        self.turn_num: int = len(starting_nums)
        self.last_spoken: int = starting_nums[-1]

        # Remember all starting numbers except the final one.
        self.last_seen: dict[int, int] = {
            number: turn
            for turn, number in enumerate(starting_nums[:-1], start=1)
        }

    def _next_spoken(self) -> int:
        """Advance one turn and return the newly spoken number."""
        previous_turn = self.last_seen.get(self.last_spoken)

        # Record the current occurrence before advancing.
        self.last_seen[self.last_spoken] = self.turn_num

        if previous_turn is None:
            self.last_spoken = 0
        else:
            self.last_spoken = self.turn_num - previous_turn

        self.turn_num += 1

        return self.last_spoken

    def run_game(self, target_turn: int) -> int:
        """Advance the game to the requested turn."""
        if target_turn < 1:
            raise ValueError("Target turn must be positive.")

        # Handle requests within the starting sequence.
        if target_turn <= len(self.starting_nums):
            return self.starting_nums[target_turn - 1]

        if target_turn < self.turn_num:
            raise ValueError("Cannot rewind the game.")

        while self.turn_num < target_turn:
            self._next_spoken()

        return self.last_spoken




def play_game(starting_numbers: list[int], target_turn: int) -> int:
    """Play a new memory game and return the requested number."""
    return CountingGameSimulator(starting_numbers).run_game(target_turn)


def solve_A(data: list[int]) -> int:
    """Solve Part A."""
    return CountingGameSimulator(data).run_game(TARGET_TURN_A)


def solve_B(data: list[int]) -> int:
    """Solve Part B."""
    return CountingGameOptimizer(data).run_game(TARGET_TURN_B)


# Testing

def run_tests_parser() -> None:
    """Test input parsing."""
    assert parse_input(TEST_DATA) == [0, 3, 6]
    assert parse_input("1,3,2\n") == [1, 3, 2]
    assert parse_input("10, 20, 30") == [10, 20, 30]
    assert parse_input("7") == [7]

    print("Parser tests passed.")


def run_tests_helpers() -> None:
    """Test individual turns using the official worked example."""

    def check_next(history: list[int], expected: int) -> None:
        game = CountingGameSimulator(history)
        game.history = history.copy()
        game.usage_count = Counter(history)

        assert game._next_spoken() == expected

    check_next([0, 3, 6], 0)
    check_next([0, 3, 6, 0], 3)
    check_next([0, 3, 6, 0, 3], 3)
    check_next([0, 3, 6, 0, 3, 3], 1)
    check_next([0, 3, 6, 0, 3, 3, 1], 0)

    print("Helper tests passed.")


def run_tests_A() -> None:
    """Test Part A against official examples and edge cases."""

    # Official worked example: first ten turns
    expected = [0, 3, 6, 0, 3, 3, 1, 0, 4, 0]

    for turn, number in enumerate(expected, start=1):
        assert play_game([0, 3, 6], turn) == number

    # Official Part A examples
    assert solve_A([0, 3, 6]) == 436
    assert solve_A([1, 3, 2]) == 1
    assert solve_A([2, 1, 3]) == 10
    assert solve_A([1, 2, 3]) == 27
    assert solve_A([2, 3, 1]) == 78
    assert solve_A([3, 2, 1]) == 438
    assert solve_A([3, 1, 2]) == 1836

    # Synthetic edge cases
    assert play_game([7], 1) == 7
    assert play_game([7], 2) == 0
    assert play_game([5, 5], 3) == 1

    # Input immutability
    starting_numbers = [0, 3, 6]
    play_game(starting_numbers, 10)
    assert starting_numbers == [0, 3, 6]

    print("Part A tests passed.")


def run_tests_B() -> None:
    """Test Part B against the official examples."""

    assert solve_B([0, 3, 6]) == 175594
    assert solve_B([1, 3, 2]) == 2578
    assert solve_B([2, 1, 3]) == 3544142
    assert solve_B([1, 2, 3]) == 261214
    assert solve_B([2, 3, 1]) == 6895259
    assert solve_B([3, 2, 1]) == 18
    assert solve_B([3, 1, 2]) == 362

    print("Part B tests passed.")


def main() -> None:
    print("Advent of Code 2020-D15")

    data = load_input()
    print(f"Loaded {len(data)} starting numbers.")

    run_tests_parser()

    # Part A
    run_tests_helpers()
    run_tests_A()

    reportA = solve_A(data)
    print(f"Part A: {reportA}")

    # Part B
    print("Please stand by..")
    run_tests_B()

    reportB = solve_B(data)
    print(f"Part B: {reportB}")


if __name__ == "__main__":
    main()

### EOF ###