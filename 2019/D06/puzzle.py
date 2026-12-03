# Advent of Code 2019 - Day 6

from pathlib import Path

def read_input(file_path):
    with open(file_path, 'r') as f:
        return [line.strip() for line in f.readlines()]

def format_orbit_map(input_data):
    return [line.strip() for line in input_data.splitlines() if line.strip()]



def create_orbit_map(data):
    orbit_map = {}
    for line in data:
        center, orbiter = line.split(')')
        orbit_map[orbiter] = center
    return orbit_map



def count_orbits(orbit_map):
    # Find the start; COM
    # Make a dictionary of orbits, where the key is the object and the value is the object it orbits
    # For each object, traverse the dictionary to count the number of orbits until you reach COM

    total_orbits = 0
    for obj in orbit_map:
        current = obj
        while current != "COM":
            current = orbit_map[current]
            total_orbits += 1
    return total_orbits



def count_transfers(orbit_map: dict[str, str]) -> int:
    # Find the orbital transfers required to move from YOU to SAN
    def get_path_to_com(start: str) -> list[str]:
        path = []
        current = start
        while current != "COM":
            current = orbit_map[current]
            path.append(current)
        return path
    # Create a path from YOU to COM
    you_path = get_path_to_com("YOU")
    # Create a path from SAN to COM
    san_path = get_path_to_com("SAN")

    # use set intersection to find the common ancestor and remove excess path
    common_ancestors = set(you_path) & set(san_path)
    you_path = [obj for obj in you_path if obj not in common_ancestors]
    #print(f"YOU path to COM: {you_path}", "common ancestors:", common_ancestors)
    san_path = [obj for obj in san_path if obj not in common_ancestors]
    #print(f"SAN path to COM: {san_path}", "common ancestors:", common_ancestors)
    # The number of transfers is the sum of the lengths of the two paths, minus the common ground
    return len(you_path) + len(san_path)
    return len(set(you_path) ^ set(san_path))




def run_tests():
    input_data = """COM)B
B)C
C)D
D)E
E)F
B)G
G)H
D)I
E)J
J)K
K)L"""

    expected_output = 42
    result = count_orbits(create_orbit_map(format_orbit_map(input_data)))
    assert result == expected_output, f"Expected {expected_output}, but got {result}"

    input_data = """COM)B
B)C
C)D
D)E
E)F
B)G
G)H
D)I
E)J
J)K
K)L
K)YOU
I)SAN"""
    expected_output = 4
    result = count_transfers(create_orbit_map(format_orbit_map(input_data)))
    assert result == expected_output, f"Expected {expected_output}, but got {result}"



if __name__ == "__main__":
    print("Advent of Code 2019 - Day 6")
    run_tests()
    input_data = read_input(Path(__file__).parent / "input.txt")
    print(f"Parsed {len(input_data):,} items.")

    # Part A
    result_A = count_orbits(create_orbit_map(input_data))
    print(f"Part A: Total orbits: {result_A}")

    # Part B
    result_B = count_transfers(create_orbit_map(input_data))
    print(f"Part B: Total transfers: {result_B}")
### EOF ###