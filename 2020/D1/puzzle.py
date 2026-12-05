# Advent of Code - 2020 - Day 1

from pathlib import Path
from itertools import combinations
from math import prod


def read_input() -> list[int]:
    """Read the input file as a list of integers."""
    return [
        int(line)
        for line in Path(__file__).with_name("input.txt").read_text().splitlines()
    ]



def find_sum_by_pair(data: list[int], sum_target: int) -> None:
    for i, value1 in enumerate(data):
        # Compare to all other values below it
        for value2 in data[i + 1:]:
            if value1 + value2 == sum_target:
                print(f"[{value1}] + [{value2}] = [{sum_target}].")
                print(f"[{value1}] x [{value2}] = [{value1 * value2}].")
                #return



def find_sum(
    data: list[int],
    sum_target: int,
    group_size: int
) -> int | None:
    for group in combinations(data, group_size):
        if sum(group) == sum_target:
            return prod(group)
    return None



def find_sum_by_triple(
    data: list[int],
    sum_target: int
) -> int | None:
    for i, value in enumerate(data):
        remaining_target = sum_target - value

        pair_product = find_sum_by_pair(
            data[i + 1:],
            remaining_target
        )

        if pair_product is not None:
            return value * pair_product

    return None



def main():
    numbers = read_input()

    # Part A
    find_sum_by_pair(numbers, 2020)

    # Part B
    ans = find_sum(numbers, 2020, 3)
    print(f"3 values product: {ans}")


if __name__ == "__main__":
    main()