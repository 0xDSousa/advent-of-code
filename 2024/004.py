import time

# def get_problem_input(filename: str) -> dict[tuple[int, int], str]:
#     with open(filename, mode="r", encoding="utf-8") as file:
#         grid = {}
#         for y, row in enumerate([line.strip() for line in file]):
#             for x, char in enumerate(row):
#                 grid[(x, y)] = char
#         return grid


def get_problem_input(filename: str) -> list[list[str]]:
    with open(filename, mode="r", encoding="utf-8") as file:
        return [list(line.strip()) for line in file]


def generate_coordinates(x: int, y: int) -> list[tuple[tuple[int, int], ...]]:
    left = [(-1, 0), (-2, 0), (-3, 0)]
    right = [(1, 0), (2, 0), (3, 0)]
    up = [(0, -1), (0, -2), (0, -3)]
    down = [(0, 1), (0, 2), (0, 3)]
    diag_upright = [(1, -1), (2, -2), (3, -3)]
    diag_upleft = [(-1, -1), (-2, -2), (-3, -3)]
    diag_downright = [(1, 1), (2, 2), (3, 3)]
    diag_downleft = [(-1, 1), (-2, 2), (-3, 3)]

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
        tmp = []
        for t in option:
            a, b = t
            if x + a < 0 or y + b < 0:
                continue
            else:
                tmp.append((x + a, y + b))
        if len(tmp) == 3:
            result.append(tuple(tmp))

    return result


def first_part(grid: list[list[str]]) -> int:
    # We can look only for the X characters nd use that as an anchor
    count = 0
    for y, row in enumerate(grid):
        for x, column in enumerate(row):
            if grid[y][x] == "X":
                coordinates = generate_coordinates(x, y)
                for coordinate in coordinates:
                    try:
                        m, a, s = coordinate
                        if (
                            grid[y][x]
                            + grid[m[1]][m[0]]
                            + grid[a[1]][a[0]]
                            + grid[s[1]][s[0]]
                            == "XMAS"
                        ):
                            count += 1
                    except IndexError:
                        continue
    return count


def second_part(grid: list[list[str]]) -> int:
    # We can look only for the A characters nd use that as an anchor
    # The words being smaller makes it easier
    count = 0
    for y, row in enumerate(grid):
        for x, column in enumerate(row):
            if grid[y][x] == "A":
                try:
                    if grid[y - 1][x - 1] + grid[y][x] + grid[y + 1][x + 1] in {
                        "MAS",
                        "SAM",
                    } and grid[y + 1][x - 1] + grid[y][x] + grid[y - 1][x + 1] in {
                        "MAS",
                        "SAM",
                    }:
                        count += 1
                except IndexError:
                    continue
    return count


if __name__ == "__main__":
    problem_input = get_problem_input(__file__.replace(".py", ".txt"))
    print("First Part")
    start = time.perf_counter_ns()
    solution = first_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 2534}")
    print("===========")
    print("Second Part")
    start = time.perf_counter_ns()
    solution = second_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 1866}")
    print("===========", end="")
