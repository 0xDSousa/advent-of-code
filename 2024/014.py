import operator
import re
import time
from functools import reduce


def get_problem_input(filename: str) -> list[tuple[tuple[int, int], tuple[int, int]]]:
    with open(filename, mode="r", encoding="utf-8") as file:
        robots = []
        expression = re.compile(r"p=(\d+),(\d+) v=(-?\d+),(-?\d+)")
        for line in file:
            match = expression.match(line.strip())
            robots.append(
                (
                    (int(match.group(1)), int(match.group(2))),
                    (int(match.group(3)), int(match.group(4))),
                )
            )
        return robots


def move(position, direction, loops, mod_x, mod_y) -> tuple[int, int]:
    return (position[0] + (direction[0] * loops)) % mod_x, (
        position[1] + (direction[1] * loops)
    ) % mod_y


def visualization(positions):
    grid = []
    for _ in range(103):
        grid.append(["."] * 101)

    for x, y in positions:
        grid[y][x] = "#"

    for row in grid:
        print("".join(row))


def first_part(robots: list[tuple[tuple[int, int], tuple[int, int]]]) -> int:
    mod_x = 101
    mod_y = 103
    final_positions = []
    for robot in robots:
        final_positions.append(move(robot[0], robot[1], 100, mod_x, mod_y))

    quadrants = {
        (0, 0): [],
        (0, 1): [],
        (1, 0): [],
        (1, 1): [],
    }

    for position in final_positions:
        x, y = position
        if x == mod_x // 2 or y == mod_y // 2:
            continue
        key_x = 0 if x < mod_x // 2 else 1
        key_y = 0 if y < mod_y // 2 else 1
        quadrants[(key_x, key_y)].append(position)

    return reduce(operator.mul, (len(v) for k, v in quadrants.items()), 1)


def second_part(robots: list[tuple[tuple[int, int], tuple[int, int]]]) -> int:
    mod_x = 101
    mod_y = 103

    center_coordinates = (mod_x // 2, mod_y // 2)
    cap = mod_x * mod_y

    lowest_distance = 10_000_000_000
    lowest_tick = -1

    tick = 0
    while tick < cap:
        tick += 1
        final_positions = []
        for robot in robots:
            final_positions.append(move(robot[0], robot[1], tick, mod_x, mod_y))
        # Robots most be close to the center for the thing
        distance_from_center = 0
        for position in final_positions:
            distance_from_center += abs(position[0] - center_coordinates[0]) + abs(
                position[1] - center_coordinates[1]
            )

        if distance_from_center < lowest_distance:
            lowest_distance = distance_from_center
            lowest_tick = tick

    return lowest_tick


if __name__ == "__main__":
    problem_input = get_problem_input(__file__.replace(".py", ".txt"))
    print("First Part")
    start = time.perf_counter_ns()
    solution = first_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 224438715}")
    print("===========")
    print("Second Part")
    start = time.perf_counter_ns()
    solution = second_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 328790210468594}")
    print("===========", end="")
