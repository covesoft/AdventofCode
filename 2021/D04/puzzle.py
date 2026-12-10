# Advent of Code - 2021 - Day 04
# Giant Squid

from pathlib import Path

# Constants and type aliases

BOARD_SIZE = 5

type Board = list[list[int]]
type BingoGame = tuple[list[int], list[Board]]


def parse_input(data: str) -> BingoGame:
    """Parse the called numbers and bingo boards."""
    blocks = data.strip().split("\n\n")

    numbers = [int(value) for value in blocks[0].split(",")]

    boards: list[Board] = []

    for block in blocks[1:]:
        board = [
            [int(value) for value in line.split()]
            for line in block.splitlines()
        ]
        boards.append(board)

    return numbers, boards


def load_input() -> BingoGame:
    """Load the bingo game from the puzzle directory."""
    return parse_input(Path(__file__).with_name("input.txt").read_text())


# Shared helpers

def has_won(board: Board, called: set[int]) -> bool:
    """Determine whether a board has a complete row or column."""
    # Check horizontal rows
    for row in board:
        if all(cell in called for cell in row):
            return True

    # Check vertical columns
    for col in zip(*board):
        if all(cell in called for cell in col):
            return True

    return False # no win found


def score_board(board: Board, called: set[int]) -> int:
    """Calculate the sum of all unmarked numbers on a board."""
    # Caller is responsible for the board being a winner
    total_unused = sum(
        value
        for row in board
        for value in row
        if value not in called
    )
    return total_unused


# Part A

def solve_A1(numbers: list[int], boards: list[Board]) -> int:
    """Calculate the final score of the first winning board."""
    called: set[int] = set()
    next_num = iter(numbers)
    while not any(has_won(board, called) for board in boards):
        called.add(next(next_num))

    winning_board = next(
        board for board in boards
        if has_won(board, called)
    )
    return score_board(winning_board, called)


# Part A

def solve_A(numbers: list[int], boards: list[Board]) -> int:
    """Calculate the final score of the first winning board."""
    called: set[int] = set()

    for number in numbers:
        called.add(number)

        winning_board = next(
            (board for board in boards if has_won(board, called)),
            None
        )

        if winning_board is not None:
            return score_board(winning_board, called) * number

    raise ValueError("No winning board found.")


# Part B

def solve_B(numbers: list[int], boards: list[Board]) -> int:
    """Calculate the final score of the last winning board."""
    called: set[int] = set()
    remaining = boards.copy()

    for number in numbers:
        called.add(number)

        # Check whether the final remaining board has won.
        if len(remaining) == 1:
            last_board = remaining[0]

            if has_won(last_board, called):
                return score_board(last_board, called) * number

        # Discard winning boards.
        remaining = [
            board for board in remaining
            if not has_won(board, called)
        ]

    raise ValueError("No remaining board found.")


# Testing

TEST_DATA = """\
7,4,9,5,11,17,23,2,0,14,21,24,10,16,13,6,15,25,12,22,18,20,8,19,3,26,1

22 13 17 11  0
 8  2 23  4 24
21  9 14 16  7
 6 10  3 18  5
 1 12 20 15 19

 3 15  0  2 22
 9 18 13 17  5
19  8  7 25 23
20 11 10 24  4
14 21 16 12  6

14 21 17 24  4
10 16 15  9 19
18  8 23 26 20
22 11 13  6  5
 2  0 12  3  7
"""

TEST_BOARD: Board = [
    [ 1,  2,  3,  4,  5],
    [ 6,  7,  8,  9, 10],
    [11, 12, 13, 14, 15],
    [16, 17, 18, 19, 20],
    [21, 22, 23, 24, 25],
]


def run_tests_parser() -> None:
    """Test parsing of called numbers and bingo boards."""
    numbers, boards = parse_input(TEST_DATA)

    assert len(numbers) == 27
    assert numbers[:5] == [7, 4, 9, 5, 11]
    assert numbers[-1] == 1

    assert len(boards) == 3
    assert all(len(board) == BOARD_SIZE for board in boards)

    assert all(
        len(row) == BOARD_SIZE
        for board in boards
        for row in board
    )

    assert boards[0][0] == [22, 13, 17, 11, 0]
    assert boards[2][-1] == [2, 0, 12, 3, 7]

    print("Parser tests passed.")


def run_tests_has_won() -> None:
    """Test horizontal and vertical bingo detection."""
    board = TEST_BOARD

    # Empty and incomplete markings
    assert not has_won(board, set())
    assert not has_won(board, {1, 2, 3, 4})
    assert not has_won(board, {1, 6, 11, 16})

    # Horizontal wins
    assert has_won(board, {1, 2, 3, 4, 5})
    assert has_won(board, {11, 12, 13, 14, 15})
    assert has_won(board, {21, 22, 23, 24, 25})

    # Vertical wins
    assert has_won(board, {1, 6, 11, 16, 21})
    assert has_won(board, {3, 8, 13, 18, 23})
    assert has_won(board, {5, 10, 15, 20, 25})

    # Diagonals do not count
    assert not has_won(board, {1, 7, 13, 19, 25})
    assert not has_won(board, {5, 9, 13, 17, 21})

    # Additional markings do not invalidate a win
    assert has_won(board, {1, 2, 3, 4, 5, 13, 19})

    # Entire board marked
    assert has_won(board, set(range(1, 26)))

    print("Bingo detection tests passed.")


def run_tests_score_board() -> None:
    """Test calculation of unmarked board values."""
    board = TEST_BOARD

    # Synthetic examples
    assert score_board(board, set()) == 325
    assert score_board(board, {1}) == 324
    assert score_board(board, {1, 2, 3, 4, 5}) == 310
    assert score_board(board, {1, 6, 11, 16, 21}) == 270
    assert score_board(board, {99}) == 325
    assert score_board(board, set(range(1, 26))) == 0

    # Official example
    numbers, boards = parse_input(TEST_DATA)
    called = set(numbers[:12])

    assert score_board(boards[2], called) == 188

    print("Board scoring tests passed.")


def run_tests_A() -> None:
    """Test Part A against official and synthetic examples."""
    # Official example
    numbers, boards = parse_input(TEST_DATA)
    assert solve_A(numbers, boards) == 4512

    # Single board, horizontal win
    assert solve_A([1, 2, 3, 4, 5], [TEST_BOARD]) == 1550

    # Single board, vertical win
    assert solve_A([1, 6, 11, 16, 21], [TEST_BOARD]) == 5670

    # Input immutability
    assert (numbers, boards) == parse_input(TEST_DATA)

    print("Part A tests passed.")


def run_tests_B() -> None:
    """Test Part B against official and synthetic examples."""
    # Official example
    numbers, boards = parse_input(TEST_DATA)
    assert solve_B(numbers, boards) == 1924

    # Single board
    assert solve_B([1, 2, 3, 4, 5], [TEST_BOARD]) == 1550

    # Input immutability
    assert (numbers, boards) == parse_input(TEST_DATA)

    print("Part B tests passed.")


def main() -> None:
    print("Advent of Code 2021-04")

    numbers, boards = load_input()

    print(f"Loaded {len(numbers)} called numbers.")
    print(f"Loaded {len(boards)} bingo boards.")

    run_tests_parser()

    run_tests_has_won()
    run_tests_score_board()

    run_tests_A()
    reportA = solve_A(numbers, boards)
    print(f"Part A: {reportA}")

    run_tests_B()
    reportB = solve_B(numbers, boards)
    print(f"Part B: {reportB}")


if __name__ == "__main__":
    main()

### EOF ###