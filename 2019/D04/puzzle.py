# Advent of Code 2019 - Day 4

from pathlib import Path


def get_input_range():
    with open(Path(__file__).parent / "input.txt") as f:
        line = f.readline().strip()
        start, end = map(int, line.split("-"))
        return start, end


def is_valid_passcode_A(passcode):
    """
    Check if a passcode is valid according to the rules of Day 4A.

    :param passcode: The passcode as an integer.
    :return: True if the passcode is valid, False otherwise.
    """
    digits = [int(d) for d in str(passcode)]
    has_double = False
    for i in range(1, len(digits)):
        if digits[i] < digits[i - 1]:
            return False
        if digits[i] == digits[i - 1]:
            has_double = True
    return has_double

def is_valid_passcode_A2(passcode):
    digits = str(passcode)

    never_decreases = all(a <= b for a, b in pairwise(digits))
    has_double = any(a == b for a, b in pairwise(digits))

    return never_decreases and has_double
    from itertools import pairwise
    for a, b in pairwise(digits):
        if b < a:
            return False
        if a == b:
            has_double = True



def is_valid_passcode_B(passcode):
    """
    Check if a passcode is valid according to the rules of Day 4B.

    :param passcode: The passcode as an integer.
    :return: True if the passcode is valid, False otherwise.
    """
    digits = [int(d) for d in str(passcode)]
    has_exact_double = False
    counts = {}

    counts[digits[0]] = 1
    for i in range(1, len(digits)):
        if digits[i] < digits[i - 1]:
            return False
        counts[digits[i]] = counts.get(digits[i], 0) + 1
    
    #print(f"{passcode}: {counts}")
    has_exact_double = any(count == 2 for count in counts.values())
    
    return has_exact_double

def is_valid_passcode_B2(passcode):
    from itertools import pairwise
    from collections import Counter
    digits = str(passcode)

    never_decreases = all(a <= b for a, b in pairwise(digits))
    has_exact_double = 2 in Counter(digits).values()

    return never_decreases and has_exact_double

def is_valid_passcode_B3(passcode):
    from collections import Counter
    digits = str(passcode)

    return (
        list(digits) == sorted(digits)
        and 2 in Counter(digits).values()
    )


def find_valid_passcodes(start, end, ruleset='A'):
    """
    Find all valid passcodes within the given range.

    :param start: The starting number of the range.
    :param end: The ending number of the range.
    :param ruleset: The ruleset to use ('A' or 'B').
    :return: A list of valid passcodes.
    """
    func = is_valid_passcode_B if ruleset == 'B' else is_valid_passcode_A
    valid_passcodes = []
    for passcode in range(start, end + 1):
        if func(passcode):
            valid_passcodes.append(passcode)
    return valid_passcodes

if __name__ == "__main__":
    print("Advent of Code 2019 - Day 4")

    start, end = get_input_range()
    print(f"Input range: {start} -> {end} | Total numbers: {end - start + 1:,}")
    valid_passcodes_A = find_valid_passcodes(start, end, ruleset='A')
    print(f"Number of valid passcodes for part A: {len(valid_passcodes_A)}")

    valid_passcodes_B = find_valid_passcodes(start, end, ruleset='B')
    print(f"Number of valid passcodes for part B: {len(valid_passcodes_B)}")


if __name__ == "__main1__":
    codes = [112233, 123444, 111122, 223450, 123789, 111111, 223333, 123345, 112345, 111123]
    codes2 = [112345,#	True
            122345,#	True
            111234,#	False
            123455] #   True
    for code in codes:
        print(f"{code}: {is_valid_passcode_B(code)}")

    letters = "ABCDE"
    print(list(zip(letters, letters[1:])))

    from itertools import pairwise
    print(list(pairwise(letters)))