import time
from collections import Counter


def get_problem_input(filename: str) -> tuple[list[int], list[int]]:
    with open(filename, mode="r", encoding="utf-8") as file:
        left, right = [], []
        for line in file:
            a, b = line.strip().split()
            left.append(int(a))
            right.append(int(b))

        return left, right


def first_part(values: tuple[list[int], list[int]]) -> int:
    left, right = values

    result = 0

    for x, y in zip(sorted(left), sorted(right)):
        result += abs(x - y)

    return result


def second_part(values: tuple[list[int], list[int]]) -> int:
    left, right = values

    result = 0

    counter = Counter(right)

    for number in left:
        result += number * counter[number]

    return result


if __name__ == "__main__":
    problem_input = get_problem_input(__file__.replace(".py", ".txt"))
    print("First Part")
    start = time.perf_counter_ns()
    solution = first_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 936063}")
    print("===========")
    print("Second Part")
    start = time.perf_counter_ns()
    solution = second_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 23150395}")
    print("===========", end="")
