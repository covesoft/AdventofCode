# Advent of Code 2019 - Day 5

from pathlib import Path
from itertools import product

def read_input(file_path):
    with open(file_path, 'r') as f:
        return [int(x) for x in f.read().strip().split(',')]
    

def intcode_computer(program):
    bank = program.copy()
    pointer = 0
    while True:
        opcode = bank[pointer]
        if opcode == 99:
            break
        elif opcode == 1:
            a, b, c = bank[pointer + 1:pointer + 4]
            bank[c] = bank[a] + bank[b]
        elif opcode == 2:
            a, b, c = bank[pointer + 1:pointer + 4]
            bank[c] = bank[a] * bank[b]
        else:
            raise ValueError(f"Unknown opcode {opcode} at position {pointer}")
        pointer += 4
    return bank





def run_tests_A():
    tests = [
        ([1, 0, 0, 0, 99], [2, 0, 0, 0, 99]),
        ([2, 3, 0, 3, 99], [2, 3, 0, 6, 99]),
        ([2, 4, 4, 5, 99, 0], [2, 4, 4, 5, 99, 9801]),
        ([1, 1, 1, 4, 99, 5, 6, 0, 99], [30,1,1,4,2,5,6,0,99]),
    ]
    for program_input, expected_output in tests:
        result = intcode_computer(program_input)
        assert result == expected_output
    print("All tests for Part A passed.")

def run_tests_B():
    # Placeholder for Part B tests
    pass

if __name__ == "__main__":
    print("Advent of Code 2019 - Day 5")
    run_tests_A()
    run_tests_B()
    input_data = read_input(Path(__file__).parent / "input.txt")
    print(f"Parsed {len(input_data):,} items.")

    # Part A
    input_value = 1
    
    # Part B