import time


def get_problem_input(filename: str) -> list[tuple[int, ...]]:
    with open(filename, mode="r", encoding="utf-8") as file:
        return [tuple(map(int, (line.strip().split(",")))) for line in file]


def first_part(corners: list[tuple[int, ...]]) -> int:
    max_square = -1
    corners = sorted(corners, key=lambda x: x[0])
    for i, left in enumerate(corners):
        for right in corners[i:]:
            if left[0] == right[0] or left[1] == right[1]:
                continue
            square = (right[0] - left[0] + 1) * (right[1] - left[1] + 1)
            if square > max_square:
                max_square = square
    return max_square


def second_part(corners: list[tuple[int, ...]]) -> int:
    pass


if __name__ == "__main__":
    problem_input = get_problem_input(__file__.replace(".py", ".txt"))
    print("First Part")
    start = time.perf_counter_ns()
    solution = first_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 96672}")
    print("===========")
    print("Second Part")
    start = time.perf_counter_ns()
    solution = second_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 22517595}")
    print("===========", end="")
