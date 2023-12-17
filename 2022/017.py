import itertools
import time


def get_problem_input(
    filename: str,
) -> dict[tuple[int, int], tuple[int, int]]:
    with open(filename, "r", encoding="utf-8") as file:
        return list(file.readline().strip())


def row(x, y):
    return [(x, y), (x + 1, y), (x + 2, y), (x + 3, y)]


def cross(x, y):
    return [(x, y), (x - 1, y + 1), (x, y + 1), (x + 1, y + 1), (x, y + 2)]


def corner(x, y):
    return [(x, y), (x + 1, y), (x + 2, y), (x + 2, y + 1), (x + 2, y + 2)]


def line(x, y):
    return [(x, y), (x, y + 1), (x, y + 2), (x, y + 3)]


def square(x, y):
    return [(x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)]


def get_next_piece(x, y, dropper=itertools.cycle([row, cross, corner, line, square])):
    return next(dropper)(x, y)


def move_left(piece):
    return [(x - 1, y) for x, y in piece]


def move_right(piece):
    return [(x + 1, y) for x, y in piece]


def move_down(piece):
    return [(x, y - 1) for x, y in piece]


def place_at_rest(piece, chamber):
    for p in piece:
        chamber[p] = "#"


def first_part(data) -> int:
    # Shapes are basically a list of transformations given an edge
    # We will always consider the bottom, left edge
    # Pieces appear fully formed
    chamber = {(x, y): "." for x in range(7) for y in range(5000)}


def second_part(data: dict[tuple[int, int], tuple[int, int]]) -> int:
    pass


if __name__ == "__main__":
    problem_input = get_problem_input("017.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {first_part(problem_input) == 4582667}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem_input)}")
    end = time.perf_counter_ns()
    # print(f"Correct: {second_part(problem_input) == 5293066988627}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
