import time


def get_problem_input(filename: str) -> list[tuple[int, ...]]:
    with open(filename, mode="r", encoding="utf-8") as file:
        return [tuple(map(int, line.strip().split("x"))) for line in file]


def first_part(dimensions: list[tuple[int, ...]]) -> int:
    result = 0

    for length, width, height in dimensions:
        sides = [length * width, width * height, height * length]
        result += min(sides) + 2 * sum(sides)

    return result


def second_part(dimensions: list[tuple[int, ...]]) -> int:
    result = 0

    for length, width, height in dimensions:
        a, b, _ = sorted([length, width, height])
        result += length * width * height + 2 * a + 2 * b

    return result


if __name__ == "__main__":
    problem_input = get_problem_input(__file__.replace(".py", ".txt"))
    print("===========")
    print("First Part")
    start = time.perf_counter_ns()
    solution = first_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {'Yes' if solution == 1606483 else 'No'}")
    print("===========")
    print("Second Part")
    start = time.perf_counter_ns()
    solution = second_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {'Yes' if solution == 3842356 else 'No'}")
    print("===========", end="")
