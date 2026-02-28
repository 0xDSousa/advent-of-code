import time


def get_problem_input(filename: str) -> list[list[str]]:
    with open(filename, mode="r", encoding="utf-8") as file:
        return [list(line.strip()) for line in file.readlines()]


def generate_coordinates(x: int, y: int) -> list[tuple[int, int]]:
    left = (-1, 0)
    right = (1, 0)
    up = (0, -1)
    down = (0, 1)
    diag_upright = (1, -1)
    diag_upleft = (-1, -1)
    diag_downright = (1, 1)
    diag_downleft = (-1, 1)

    options = [
        left,
        right,
        up,
        down,
        diag_upright,
        diag_downright,
        diag_upleft,
        diag_downleft,
    ]

    result = []
    for option in options:
        a, b = option
        if x + a < 0 or y + b < 0:
            continue
        else:
            result.append((x + a, y + b))

    return result


def first_part(grid: list[list[str]]) -> int:
    # We can look only for the X characters nd use that as an anchor
    rolls = 0
    for y, row in enumerate(grid):
        for x, column in enumerate(row):
            if grid[y][x] == "@":
                count = 0
                coordinates = generate_coordinates(x, y)
                for a, b in coordinates:
                    try:
                        if grid[b][a] == "@":
                            count += 1
                    except IndexError:
                        continue
                if count < 4:
                    rolls += 1

    return rolls


def second_part(grid: list[list[str]]) -> int:
    rolls = 0
    while True:
        pre_rolls = rolls
        grid_copy = grid.copy()
        for y, row in enumerate(grid):
            for x, column in enumerate(row):
                if grid[y][x] == "@":
                    count = 0
                    coordinates = generate_coordinates(x, y)
                    for a, b in coordinates:
                        try:
                            if grid[b][a] == "@":
                                count += 1
                        except IndexError:
                            continue
                    if count < 4:
                        grid_copy[y][x] = "."
                        rolls += 1
        if pre_rolls == rolls:  # No more removals
            return rolls
        else:
            grid = grid_copy


if __name__ == "__main__":
    problem_input = get_problem_input(__file__.replace(".py", ".txt"))
    print("First Part")
    start = time.perf_counter_ns()
    solution = first_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 17193}")
    print("===========")
    print("Second Part")
    start = time.perf_counter_ns()
    solution = second_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 171297349921310}")
    print("===========", end="")
