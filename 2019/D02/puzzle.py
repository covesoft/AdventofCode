# Advent of Code 2019 - Day 2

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

def run_demo():
    codecs = [
        [1, 0, 0, 0, 99],
        [2, 3, 0, 3, 99],
        [2, 4, 4, 5, 99, 0],
        [1, 1, 1, 4, 99, 5, 6, 0, 99],
    ]
    for codec in codecs:
        res = intcode_computer(codec)
        print(f"Where: {codec} => {res}")



def find_noun_verb1(program, target_output):
    for noun, verb in product(range(100), range(100)):
        test_program = program.copy()
        test_program[1] = noun
        test_program[2] = verb
        output = intcode_computer(test_program)
        if output[0] == target_output:
            result = 100 * noun + verb
            return result

    raise ValueError("No valid noun and verb found")


def find_noun_verb(program, target_output):
    try:
        noun, verb = next(
            (noun, verb)
            for noun, verb in product(range(100), repeat=2)
            if intcode_computer([*program[:1], noun, verb, *program[3:]])[0] == target_output
        )
        return 100 * noun + verb
    except StopIteration:
        return None





if __name__ == "__main__":
    print("Advent of Code 2019 - Day 2")
    input_data = read_input(Path(__file__).parent / "input.txt")
    print(f"Parsed {len(input_data):,} items.")
    if False:
        run_demo()

    # Part 1
    # Set the "1202 program alarm" state
    # Set the values at position 1 and 2 to 12 and 2 respectively
    input_data[1] = 12
    input_data[2] = 2
    result = intcode_computer(input_data)
    print(f"Part 1: Value at position 0 after processing: {result[0]}")

    # Part 2
    # Find the noun and verb that cause the program to produce the output 19690720
    MOON_LANDING = 19690720
    result = find_noun_verb(input_data, MOON_LANDING)
    print(f"Part 2: Noun and verb that produce {MOON_LANDING}: {result}")
### EOF ###