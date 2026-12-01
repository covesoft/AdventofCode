# Advent of Code 2019 - Day 3




def nearest_intersection(wire1, wire2):
    """
    Find the nearest intersection of two wires.

    :param wire1: The first wire's path as a string.
    :param wire2: The second wire's path as a string.
    :return: The Manhattan distance to the nearest intersection.
    """
    # Implementation goes here
    pass



def test_engine():
    tests = [
        ("R8,U5,L5,D3", "U7,R6,D4,L4", 6),
        ("R75,D30,R83,U83,L12,D49,R71,U7,L72", "U62,R66,U55,R34,D71,R55,D58,R83", 159),
        ("R98,U47,R26,D63,R33,U87,L62,D20,R33,U53,R51", "U98,R91,D20,R16,D67,R40,U7,R15,U6,R7", 135),
    ]
    for wire1, wire2, expected in tests:
        result = nearest_intersection(wire1, wire2)
        print(f"Wire 1: {wire1}")
        print(f"Wire 2: {wire2}")
        print(f"Expected: {expected}, Got: {result}")
        print()




if __name__ == "__main__":
    print("Advent of Code 2019 - Day 3")
    test_engine()

    

