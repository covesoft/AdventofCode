# Advent of Code - 2021 - Day 08
# Seven Segment Search

from pathlib import Path
from collections import defaultdict

type Pattern = frozenset[str]
type Entry = tuple[list[Pattern], list[Pattern]]
type DisplayNotes = list[Entry]
type Decoder = dict[Pattern, int]

UNIQUE_LENGTHS = {2, 3, 4, 7}


def parse_input(data: str) -> DisplayNotes:
    """Parse signal patterns and output patterns for each display."""
    entries: DisplayNotes = []
    for line in data.splitlines():
        if not line.strip():
            continue
        signals, output = line.split('|')
        entries.append((
            [frozenset(word) for word in signals.split()],
            [frozenset(word) for word in output.split()],
        ))
    return entries


def load_input() -> DisplayNotes:
    """Load display notes from the puzzle directory."""
    return parse_input(Path(__file__).with_name('input.txt').read_text())


# Part A

def solve_A(entries: DisplayNotes) -> int:
    """Count output digits with unique segment counts."""
    return sum(
        len(pattern) in UNIQUE_LENGTHS
        for _, output in entries
        for pattern in output
    )


# Part B

def build_decoder(signals: list[Pattern]) -> Decoder:
    """Deduce all ten digits using segment counts and set containment."""
    by_length: dict[int, list[Pattern]] = defaultdict(list)
    for pattern in signals:
        by_length[len(pattern)].append(pattern)

    digits: dict[int, Pattern] = {}
    digits[1], = by_length[2]
    digits[7], = by_length[3]
    digits[4], = by_length[4]
    digits[8], = by_length[7]

    # Six-segment digits: 0, 6, 9.
    for pattern in by_length[6]:
        if digits[4] <= pattern:
            digits[9] = pattern
        elif digits[1] <= pattern:
            digits[0] = pattern
        else:
            digits[6] = pattern

    # Five-segment digits: 2, 3, 5.
    for pattern in by_length[5]:
        if digits[1] <= pattern:
            digits[3] = pattern
        elif pattern <= digits[6]:
            digits[5] = pattern
        else:
            digits[2] = pattern

    return {pattern: digit for digit, pattern in digits.items()}


def decode_output(entry: Entry) -> int:
    """Decode one display's four-digit output value."""
    signals, output = entry
    decoder = build_decoder(signals)
    return int(''.join(str(decoder[pattern]) for pattern in output))


def solve_B(entries: DisplayNotes) -> int:
    """Sum the decoded output values of all displays."""
    return sum(decode_output(entry) for entry in entries)


# Testing

SINGLE_EXAMPLE = 'acedgfb cdfbe gcdfa fbcad dab cefabd cdfgeb eafb cagedb ab | cdfeb fcadb cdfeb cdbaf'
TEST_DATA = '''be cfbegad cbdgef fgaecd cgeb fdcge agebfd fecdb fabcd edb | fdgacbe cefdb cefbgd gcbe
edbfga begcd cbg gc gcadebf fbgde acbgfd abcde gfcbed gfec | fcgedb cgb dgebacf gc
fgaebd cg bdaec gdafb agbcfd gdcbef bgcad gfac gcb cdgabef | cg cg fdcagb cbg
fbegcd cbd adcefb dageb afcb bc aefdc ecdab fgdeca fcdbega | efabcd cedba gadfec cb
aecbfdg fbg gf bafeg dbefa fcge gcbea fcaegb dgceab fcbdga | gecf egdcabf bgf bfgea
fgeab ca afcebg bdacfeg cfaedg gcfdb baec bfadeg bafgc acf | gebdcfa ecba ca fadegcb
dbcfg fgd bdegcaf fgec aegbdf ecdfab fbedc dacgb gdcebf gf | cefg dcbef fcge gbcadfe
bdfegc cbegaf gecbf dfcage bdacg ed bedf ced adcbefg gebcd | ed bcgafe cdgba cbgef
 egadfb cdbfeg cegd fecab cgb gbdefca cg fgcdab egfdb bfceg | gbdfcae bgc cg cgb
 gcafb gcf dcaebfg ecagb gf abcdeg gaef cafbge fdbac fegbdc | fgae cfgab fg bagce'''


def run_tests_parser() -> None:
    """Test parsing and order-independent pattern representation."""
    entries = parse_input(TEST_DATA)
    assert len(entries) == 10
    assert all(len(s) == 10 and len(o) == 4 for s, o in entries)
    assert entries[0][0][0] == frozenset('be')
    assert entries[0][1][0] == frozenset('fdgacbe')
    assert parse_input('') == []
    assert parse_input(' ab ba | ba ab\n\n') == [
        ([frozenset('ab')] * 2, [frozenset('ab')] * 2)
    ]
    print('Parser tests passed.')


def run_tests_A() -> None:
    """Test unique-length output counting."""
    assert solve_A(parse_input(TEST_DATA)) == 26
    assert solve_A(parse_input(SINGLE_EXAMPLE)) == 0
    assert solve_A(parse_input('ab | ab abc abcd abcdefg abcde abcdef')) == 4
    assert solve_A([]) == 0
    print('Part A tests passed.')


def run_tests_decoder() -> None:
    """Verify every digit in the official single-display example."""
    signals, _ = parse_input(SINGLE_EXAMPLE)[0]
    expected = ['cagedb', 'ab', 'gcdfa', 'fbcad', 'eafb',
                'cdfbe', 'cdfgeb', 'dab', 'acedgfb', 'cefabd']
    decoder = {frozenset(word): digit for digit, word in enumerate(expected)}
    assert build_decoder(signals) == decoder
    assert build_decoder(signals[::-1]) == decoder
    assert signals == parse_input(SINGLE_EXAMPLE)[0][0]
    print('Decoder tests passed.')


def run_tests_B() -> None:
    """Test individual output values and their total."""
    entries = parse_input(TEST_DATA)
    assert decode_output(parse_input(SINGLE_EXAMPLE)[0]) == 5353
    assert [decode_output(entry) for entry in entries] == [
        8394, 9781, 1197, 9361, 4873, 8418, 4548, 1625, 8717, 4315
    ]
    assert solve_B(entries) == 61229
    assert solve_B([]) == 0
    signals, _ = parse_input(SINGLE_EXAMPLE)[0]
    assert decode_output((signals, [frozenset('cagedb')] * 3 + [frozenset('ab')])) == 1
    assert entries == parse_input(TEST_DATA)
    print('Part B tests passed.')


def main() -> None:
    print('Advent of Code 2021-08')
    entries = load_input()
    print(f'Loaded {len(entries)} display entries.')
    run_tests_parser()
    run_tests_A()
    print(f'Part A: {solve_A(entries)}')
    run_tests_decoder()
    run_tests_B()
    print(f'Part B: {solve_B(entries)}')


if __name__ == '__main__':
    main()

### EOF ###
