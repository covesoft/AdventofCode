
from pathlib import Path

def read_input(file_path):
    with open(file_path, 'r') as file:
        return file.read().strip()

def parse_input(input_data):
    items = input_data.splitlines()
    return items



def mass_to_fuel(mass):
    return mass // 3 - 2

def solve_puzzleA(items):
    total_fuel = sum(mass_to_fuel(int(mass)) for mass in items)
    return total_fuel

def solve_puzzleB(items):
    total_fuel = 0
    for mass in items:
        fuel = mass_to_fuel(int(mass))
        while fuel > 0:
            total_fuel += fuel
            fuel = mass_to_fuel(fuel)
    return total_fuel




if __name__ == "__main__":
    print("Advent of Code 2019 - Day 1")
    input_data = read_input(Path(__file__).parent / "input.txt")
    items = parse_input(input_data)
    print(f"Parsed {len(items):,} items.")

    result = solve_puzzleA(items)
    print("Part 1A result:", result)

    result = solve_puzzleB(items)
    print("Part 1B result:", result)