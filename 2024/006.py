import copy
import time
from collections import defaultdict


def get_problem_input(
    filename: str,
) -> tuple[dict[tuple[int, int], str], tuple[int, int]]:
    with open(filename, mode="r", encoding="utf-8") as file:
        guard = None
        grid = {}
        for y, row in enumerate(line.strip() for line in file):
            for x, column in enumerate(row):
                grid[(x, y)] = column
                if column == "^":
                    guard = (x, y)
        return grid, guard


def turn_right(current: tuple[int, int]) -> tuple[int, int]:
    match current:
        case (0, -1):
            return 1, 0
        case (1, 0):
            return 0, 1
        case (0, 1):
            return -1, 0
        case (-1, 0):
            return 0, -1
        case _:
            raise ValueError


def proposed_move(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    return a[0] + b[0], a[1] + b[1]


def first_part(intel: tuple[dict[tuple[int, int], str], tuple[int, int]]) -> int:
    grid, guard = intel
    grid = copy.deepcopy(grid)
    # For the first part we can simply simulate
    direction = (0, -1)  # Up
    while True:
        # Mark position as X
        grid[guard] = "X"
        # Check for obstacles
        new_position = proposed_move(guard, direction)
        if new_position not in grid:
            return len([v for v in grid.values() if v == "X"])

        if grid[new_position] != "#":
            guard = new_position
        else:
            direction = turn_right(direction)


def simulate_patrol(
    patrol_grid: dict[tuple[int, int], str], starting_position: tuple[int, int]
) -> int:
    direction = (0, -1)  # Up

    visited = set()
    position = tuple(starting_position)

    while True:
        if (position, direction) in visited:
            return 1

        new_position = proposed_move(position, direction)

        # We have exited the grid
        if new_position not in patrol_grid:
            return 0

        if patrol_grid[new_position] != "#":
            # We are moving from it, it has been visited
            visited.add((position, direction))
            position = new_position
        else:
            direction = turn_right(direction)


def second_part(intel: tuple[dict[tuple[int, int], str], tuple[int, int]]) -> int:
    grid, guard = intel
    later = tuple(guard)
    result = 0

    # For the first part we can simply simulate
    direction = (0, -1)  # Up
    new_grid = copy.deepcopy(grid)

    visited = defaultdict(list)

    while True:
        # Mark position as X
        new_grid[guard] = "X"
        visited[guard].append(direction)
        # Check for obstacles
        new_position = proposed_move(guard, direction)
        if new_position not in new_grid:
            break

        if new_grid[new_position] != "#":
            guard = new_position
        else:
            direction = turn_right(direction)

    dots = [k for k, v in new_grid.items() if v == "X"]

    for dot in dots:
        speculative_grid = copy.deepcopy(new_grid)
        speculative_grid[dot] = "#"
        result += simulate_patrol(speculative_grid, later)

    return result


if __name__ == "__main__":
    problem_input = get_problem_input(__file__.replace(".py", ".txt"))
    print("First Part")
    start = time.perf_counter_ns()
    solution = first_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 5208}")
    print("===========")
    print("Second Part")
    start = time.perf_counter_ns()
    solution = second_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 1972}")
    print("===========", end="")
