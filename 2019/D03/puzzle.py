# Advent of Code 2019 - Day 3
from pathlib import Path

def get_input_wires():
    with open(Path(__file__).parent / "input.txt") as f:
        lines = f.readlines()
        wire1 = lines[0].strip()
        wire2 = lines[1].strip()
        return wire1, wire2

def traverse_wire(wire):
    """
    Traverse the wire path and return a set of coordinates visited by the wire.

    :param wire: The wire's path as a string.
    :return: A set of (x, y) coordinates visited by the wire.
    """
    x, y = 0, 0
    visited = set()
    for segment in wire.split(","):
        direction = segment[0]
        length = int(segment[1:])
        for _ in range(length):
            if direction == "U":
                y += 1
            elif direction == "D":
                y -= 1
            elif direction == "L":
                x -= 1
            elif direction == "R":
                x += 1
            visited.add((x, y))
    return visited



def nearest_intersection(wire1, wire2):
    """
    Find the nearest intersection of two wires.

    :param wire1: The first wire's path as a string.
    :param wire2: The second wire's path as a string.
    :return: The Manhattan distance to the nearest intersection.
    """
    w1 = traverse_wire(wire1)
    w2 = traverse_wire(wire2)
    #print(w1 & w2)
    nearest = min(abs(x) + abs(y) for x, y in (w1 & w2))
    return nearest



def test_engine():
    tests = [
        ("R8,U5,L5,D3", "U7,R6,D4,L4", 6),
        ("R75,D30,R83,U83,L12,D49,R71,U7,L72", "U62,R66,U55,R34,D71,R55,D58,R83", 159),
        ("R98,U47,R26,D63,R33,U87,L62,D20,R33,U53,R51", "U98,R91,D20,R16,D67,R40,U7,R15,U6,R7", 135),
    ]
    for wire1, wire2, expected in tests:
        result = nearest_intersection(wire1, wire2)
        if False:
            print(f"Wire 1: {wire1}")
            print(f"Wire 2: {wire2}")
            print(f"Expected: {expected}, Got: {result}")
            print()
        assert result == expected, f"Test failed for wires: {wire1}, {wire2}. Expected: {expected}, Got: {result}"
    print("All tests passed!")




# Part B: Find the intersection with the fewest combined steps
def find_fewest_combined_steps(wire1path, wire2path):
    """
    Find the intersection with the fewest combined steps for two wires.
    """
    def trace_wire_steps(wirepath):
        x, y = 0, 0
        steps_taken = 0
        steps_dict = {}
        steps_set = set() #unused
        for vector in wirepath.split(","):
            direction = vector[0]
            length = int(vector[1:])
            for _ in range(length):
                if direction == "U":
                    y += 1
                elif direction == "D":
                    y -= 1
                elif direction == "L":
                    x -= 1
                elif direction == "R":
                    x += 1
                steps_taken += 1
                if (x, y) not in steps_set:
                    steps_dict[(x, y)] = steps_taken
                    steps_set.add((x, y))
        return steps_dict

    w1_steps = trace_wire_steps(wire1path)
    w2_steps = trace_wire_steps(wire2path)

    intersections = set(w1_steps.keys()) & set(w2_steps.keys())
    fewest_steps = min(w1_steps[point] + w2_steps[point] for point in intersections)

    return fewest_steps



if __name__ == "__main__":
    print("Advent of Code 2019 - Day 3")
    test_engine()

    red_wire, blue_wire = get_input_wires()

    # Part A: Find the nearest intersection distance
    distance = nearest_intersection(red_wire, blue_wire)
    print(f"Nearest intersection distance: {distance}")

    # Test case 1
    assert find_fewest_combined_steps("R75,D30,R83,U83,L12,D49,R71,U7,L72", "U62,R66,U55,R34,D71,R55,D58,R83") == 610
    # Test case 2
    assert find_fewest_combined_steps("R98,U47,R26,D63,R33,U87,L62,D20,R33,U53,R51", "U98,R91,D20,R16,D67,R40,U7,R15,U6,R7") == 410

    # Part B: Find the intersection with the fewest combined steps
    fewest_steps = find_fewest_combined_steps(red_wire, blue_wire)
    print(f"Fewest combined steps to an intersection: {fewest_steps}")