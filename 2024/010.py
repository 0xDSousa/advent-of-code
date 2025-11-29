import time
from collections import namedtuple

Track = namedtuple("Track", ["x", "y", "number"])


def get_problem_input(filename: str) -> list[list[int]]:
    with open(filename, mode="r", encoding="utf-8") as file:
        return [list(map(int, line.strip())) for line in file]


def get_options(position: tuple[int, int]) -> list[tuple[int, int]]:
    options = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    x, y = position
    return [(x + a, y + b) for a, b in options if x + a >= 0 and y + b >= 0]


def find_hiking_paths(position, grid, trail, solutions):
    if len(trail) > 1 and (trail[-1] - trail[-2]) != 1:
        return

    if len(trail) > 10:
        return

    if trail == [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]:
        solutions.add(position)
        return

    for option in get_options(position):
        x, y = option
        try:
            number = grid[y][x]
            if number - trail[-1] != 1:
                continue
            trail.append(number)
            find_hiking_paths(option, grid, trail, solutions)
            trail.pop()
        except IndexError:
            continue

    return len(solutions)


def find_unique_hiking_paths(position: Track, grid, trail, solutions):
    if len(trail) > 1 and (trail[-1].number - trail[-2].number) != 1:
        return

    if len(trail) > 10:
        return

    if [t.number for t in trail] == [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]:
        solutions.add(tuple(trail))
        return

    for option in get_options((position.x, position.y)):
        x, y = option
        try:
            number = grid[y][x]
            if number - trail[-1].number != 1:
                continue
            tmp = Track(x, y, number)
            trail.append(tmp)
            find_unique_hiking_paths(tmp, grid, trail, solutions)
            trail.pop()
        except IndexError:
            continue

    return len(solutions)


def first_part(grid: list[list[int]]) -> int:
    # First grab all the zeros
    trailheads = []
    for y, row in enumerate(grid):
        for x, val in enumerate(row):
            if val == 0:
                trailheads.append((x, y))

    score = 0
    for trailhead in trailheads:
        score += find_hiking_paths(
            trailhead, grid, [grid[trailhead[1]][trailhead[0]]], set()
        )

    return score


def second_part(grid: list[list[int]]) -> int:
    # First grab all the zeros
    trailheads = []
    for y, row in enumerate(grid):
        for x, val in enumerate(row):
            if val == 0:
                trailheads.append((x, y))

    score = 0
    for trailhead in trailheads:
        starter = Track(trailhead[0], trailhead[1], grid[trailhead[1]][trailhead[0]])
        score += find_unique_hiking_paths(starter, grid, [starter], set())

    return score


if __name__ == "__main__":
    problem_input = get_problem_input(__file__.replace(".py", ".txt"))
    print("First Part")
    start = time.perf_counter_ns()
    solution = first_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 5512534574980}")
    print("===========")
    print("Second Part")
    start = time.perf_counter_ns()
    solution = second_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 328790210468594}")
    print("===========", end="")
