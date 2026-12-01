
from collections import Counter
from pathlib import Path

def read_input(file_path):
    with open(file_path, 'r') as file:
        return file.read().strip()

def parse_input(input_data):
    items = input_data.splitlines()
    return items

def solve_puzzleA(items):
    item_counts = Counter(items)
    a, b, c = item_counts.most_common(3)
    print(f"Most common items: {a}, {b}, {c}")
    return int(a[0]) * int(b[0]) * int(c[0])

def solve_puzzleB(items):
    item_counts = Counter(items)
    a, b, c = item_counts.most_common()[-3:]  # Get the least common items
    print(f"Least common items: {a}, {b}, {c}")
    return int(a[0]) * int(b[0]) * int(c[0])


if __name__ == "__main__":
    print("Advent of Code 2026 - Day 1")
    input_data = read_input(Path(__file__).parent / "input.txt")
    items = parse_input(input_data)
    print(f"Parsed {len(items):,} items.")

    result = solve_puzzleA(items)
    print("Part 1A result:", result)

    result = solve_puzzleB(items)
    print("Part 1B result:", result)