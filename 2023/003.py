import functools
import operator
import time
from collections import defaultdict


def get_problem_input(filename):
    with open(filename, "r", encoding="utf-8") as file:
        data = [list(line.strip()) for line in file]
        return data


def get_adjacent(schematic: list[list[str]]) -> set[tuple[int, int]]:
    def get_adjacent_squares(
        x: int, y: int, max_x=len(schematic[0]), max_y=len(schematic)
    ) -> list[tuple]:
        return [
            t
            for t in [
                (x - 1, y),
                (x + 1, y),
                (x, y + 1),
                (x, y - 1),
                (x, y),
                (x + 1, y + 1),
                (x + 1, y - 1),
                (x - 1, y + 1),
                (x - 1, y - 1),
            ]
            if 0 <= t[0] < max_x and 0 <= t[1] < max_y
        ]

    adjacent = set()
    for y, row in enumerate(schematic):
        for x, column in enumerate(row):
            if column != "." and not column.isdigit():
                adjacent.update(get_adjacent_squares(x, y))

    return adjacent


def get_gear_adjacent(
    schematic: list[list[str]],
) -> dict[tuple[int, int], tuple[int, int]]:
    def get_adjacent_squares(
        x: int, y: int, max_x=len(schematic[0]), max_y=len(schematic)
    ) -> list[tuple]:
        return [
            t
            for t in [
                (x - 1, y),
                (x + 1, y),
                (x, y + 1),
                (x, y - 1),
                (x, y),
                (x + 1, y + 1),
                (x + 1, y - 1),
                (x - 1, y + 1),
                (x - 1, y - 1),
            ]
            if 0 <= t[0] < max_x and 0 <= t[1] < max_y
        ]

    adjacent = defaultdict(list)
    for y, row in enumerate(schematic):
        for x, column in enumerate(row):
            if column == "*":
                squares = get_adjacent_squares(x, y)
                for sq in squares:
                    adjacent[sq].append((x, y))

    return adjacent


def first_part(schematic: list[list[str]]) -> int:
    value = 0
    adjacent = get_adjacent(schematic)
    for y, row in enumerate(schematic):
        digit_stack = []
        coordinate_stack = []
        for x, column in enumerate(row):
            if column.isdigit():
                digit_stack.append(column)
                coordinate_stack.append((x, y))
            else:
                if digit_stack:
                    number = int("".join(digit_stack))
                    if any(coordinate in adjacent for coordinate in coordinate_stack):
                        value += number
                digit_stack = []
                coordinate_stack = []
        else:  # Account for a row that ends in a number with no "."
            if digit_stack:
                number = int("".join(digit_stack))
                if any(coordinate in adjacent for coordinate in coordinate_stack):
                    value += number

    return value


def second_part(schematic: list[list[str]]) -> int:
    value = 0
    adjacent = get_gear_adjacent(schematic)
    gear_pairings = defaultdict(list)

    for y, row in enumerate(schematic):
        digit_stack = []
        coordinate_stack = []
        for x, column in enumerate(row):
            if column.isdigit():
                digit_stack.append(column)
                coordinate_stack.append((x, y))
            else:
                if digit_stack:
                    number = int("".join(digit_stack))
                    gears = set()
                    for coordinate in coordinate_stack:
                        gears.update(adjacent.get(coordinate, []))
                    if gears:
                        for g in gears:
                            gear_pairings[g].append(number)
                digit_stack = []
                coordinate_stack = []
        else:  # Account for a row that ends in a number with no "."
            if digit_stack:
                number = int("".join(digit_stack))
                gears = set()
                for coordinate in coordinate_stack:
                    gears.update(adjacent.get(coordinate, []))
                if gears:
                    for g in gears:
                        gear_pairings[g].append(number)

    for gear, values in gear_pairings.items():
        if len(values) == 2:
            value += functools.reduce(operator.mul, values)

    return value


if __name__ == "__main__":
    problem_input = get_problem_input("003.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {first_part(problem_input) == 559667}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {second_part(problem_input) == 1150}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
