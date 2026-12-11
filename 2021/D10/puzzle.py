# Advent of Code - 2021 - Day 10
# Syntax Scoring

from pathlib import Path

BRACKET_PAIRS: dict[str, str] = {
    '(': ')',
    '[': ']',
    '{': '}',
    '<': '>',
}

CORRUPTION_SCORES: dict[str, int] = {
    ')': 3,
    ']': 57,
    '}': 1197,
    '>': 25137,
}

COMPLETION_SCORES: dict[str, int] = {
    ')': 1,
    ']': 2,
    '}': 3,
    '>': 4,
}


def parse_input(data: str) -> list[str]:
    """Parse navigation subsystem lines."""
    return [line.strip() for line in data.splitlines() if line.strip()]


def load_input() -> list[str]:
    """Load input from the puzzle directory."""
    return parse_input(Path(__file__).with_name('input.txt').read_text())


def parse_chunks(line: str) -> tuple[str | None, str]:
    """Return the first illegal closer and the required completion string.

    Corrupted lines return (illegal_char, '').
    Complete lines return (None, '').
    Incomplete lines return (None, missing_chars).
    """
    stack: list[str] = []
    for char in line:
        if char in BRACKET_PAIRS:
            stack.append(char)
        elif char in CORRUPTION_SCORES:
            if not stack or BRACKET_PAIRS[stack[-1]] != char:
                return char, ''
            stack.pop()
        else:
            raise ValueError(f'Unexpected character: {char!r}')

    missing_chars = ''.join(BRACKET_PAIRS[char] for char in reversed(stack))
    return None, missing_chars


# Part A

def score_corrupted_line(line: str) -> int:
    """Return the syntax error score of one line, or zero."""
    illegal, missing = parse_chunks(line)
    print(line, illegal, missing, sep=" <==> ")
    if not missing:
        return 0
    return CORRUPTION_SCORES[missing[0]]

def solve_A(data: list[str]) -> int:
    """Return the total syntax error score."""
    raise NotImplementedError


# Part B

def score_completion(missing_chars: str) -> int:
    """Return the autocomplete score of a completion string."""
    raise NotImplementedError


def get_completion_scores(data: list[str]) -> list[int]:
    """Collect autocomplete scores for incomplete, non-corrupted lines."""
    raise NotImplementedError


def solve_B(data: list[str]) -> int:
    """Return the middle autocomplete score."""
    raise NotImplementedError


# Testing

TEST_DATA = """[({(<(())[]>[[{[]{<()<>>
[(()[<>])]({[<{<<[]>>(
{([(<{}[<>[]}>{[]{[(<()>
(((({<>}<{<{<>}{[]{[]{}
[[<[([]))<([[{}[[()]]]
[{[{({}]{}}([{[{{{}}([]
{<[[]]>}<{[{[{[]{()[[[]
[<(<(<(<{}))><([]([]()
<{([([[(<>()){}]>(<<{{
<{([{{}}[<[[[<>{}]]]>[]]"""


def run_tests_parser() -> None:
    """Test input parsing and chunk parsing."""
    assert parse_input(' []\n\n ()\n') == ['[]', '()']
    assert len(parse_input(TEST_DATA)) == 10
    assert parse_chunks('') == (None, '')
    assert parse_chunks('([])') == (None, '')
    assert parse_chunks('([') == (None, '])')
    assert parse_chunks('([)]') == (')', '')
    assert parse_chunks(']') == (']', '')
    assert parse_chunks('(((') == (None, ')))')
    assert parse_chunks('<([]') == (None, ')>')
    data = parse_input(TEST_DATA)
    assert parse_chunks(data[0]) == (None, '}}]])})]')
    assert parse_chunks(data[2]) == ('}', '')
    print('Parser tests passed.')


def run_tests_A() -> None:
    """Test syntax error scoring."""
    assert score_corrupted_line('([])') == 0
    assert score_corrupted_line('([') == 0
    assert score_corrupted_line('([)]') == 3
    data = parse_input(TEST_DATA)
    for index, expected in [(2, 1197), (4, 3), (5, 57), (7, 3), (8, 25137)]:
        assert score_corrupted_line(data[index]) == expected
    assert solve_A(data) == 26397
    print('Part A tests passed.')


def run_tests_B() -> None:
    """Test autocomplete scoring and score collection."""
    assert score_completion(')') == 1
    assert score_completion(']') == 2
    assert score_completion('}}]])})]') == 288957
    assert get_completion_scores(['()', '([)]', '(']) == [1]
    data = parse_input(TEST_DATA)
    assert sorted(get_completion_scores(data)) == [294, 5566, 288957, 995444, 1480781]
    assert solve_B(data) == 288957
    print('Part B tests passed.')


def main() -> None:
    print('Advent of Code 2021-10')
    run_tests_parser()
    data = load_input()
    print(f'Loaded {len(data)} lines.')

    # Part A
    run_tests_A()
    # reportA = solve_A(data)
    # print(f'Part A: {reportA}')

    # run_tests_B()
    # reportB = solve_B(data)
    # print(f'Part B: {reportB}')


if __name__ == '__main__':
    main()

### EOF ###
