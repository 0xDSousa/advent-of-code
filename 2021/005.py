import time
from collections import Counter


def get_problem_input(filename: str) -> list[list[str]]:
    with open(filename, "r", encoding="utf-8") as file:
        data = [line.strip().split(" -> ") for line in file.readlines()]

    return data


def parse_point(point: str) -> map:
    return map(int, point.split(","))


def is_horizontal(x1: int, x2: int) -> bool:
    return x1 == x2


def is_vertical(y1: int, y2: int) -> bool:
    return y1 == y2


def process_horizontal_line(
    dots: list[tuple[int, int]], x: int, origin: int, terminus: int
):
    while origin <= terminus:
        dots.append((x, origin))
        origin += 1


def process_vertical_line(
    dots: list[tuple[int, int]], y: int, origin: int, terminus: int
):
    while origin <= terminus:
        dots.append((origin, y))
        origin += 1


def process_diagonal_line(
    dots: list[tuple[int, int]], x1: int, y1: int, x2: int, y2: int
):
    # Lines are at a 45-degree angle so just choose a starting point, it doesn't matter
    x_start, y_start = x1, y1

    # Now determine the direction of travel, essentially slope
    x_delta = -1 if x2 <= x1 else 1
    y_delta = -1 if y2 <= y1 else 1

    # We start and go on until we reach the other side
    while x_start != x2 and y_start != y2:
        dots.append((x_start, y_start))
        x_start += x_delta
        y_start += y_delta

    dots.append((x_start, y_start))


def process_lines(points: list[list[str]], diagonal: bool = False):
    dots = []
    for origin, terminus in points:
        x1, y1 = parse_point(origin)
        x2, y2 = parse_point(terminus)

        if is_horizontal(x1, x2):
            process_horizontal_line(dots, x1, min(y1, y2), max(y1, y2))
        elif is_vertical(y1, y2):
            process_vertical_line(dots, y1, min(x1, x2), max(x1, x2))
        elif diagonal:  # False for first part, True for second
            process_diagonal_line(dots, x1, y1, x2, y2)

    return dots


def first_part(data: list[list[str]]) -> int:
    points = process_lines(data, diagonal=False)

    return sum(v >= 2 for v in Counter(points).values())


def second_part(data: list[list[str]]) -> int:
    points = process_lines(data, diagonal=True)

    return sum(v >= 2 for v in Counter(points).values())


if __name__ == "__main__":
    problem_input = get_problem_input("005.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem_input)}")
    end = time.perf_counter_ns()
    # Solving the problem modifies the input
    print(f"Correct: {first_part(problem_input) == 4826}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {second_part(problem_input) == 16793}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
