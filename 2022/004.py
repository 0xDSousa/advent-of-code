import operator
import time


def get_problem_input(filename: str) -> list[tuple[int, int]]:
    with open(filename, "r", encoding="utf-8") as file:
        data = []
        for line in file:
            first, second = line.strip().split(",")
            data.append(
                (tuple(map(int, first.split("-"))), tuple(map(int, second.split("-"))))
            )
        return data


def first_part(data: list[tuple[int, int]]) -> int:
    result = 0
    for a, b in data:
        start_a, end_a = min(a, b, key=operator.itemgetter(0))
        start_b, end_b = max(a, b, key=operator.itemgetter(0))
        if start_b >= start_a and end_b <= end_a:
            result += 1

    return result


def second_part(data: list[tuple[int, int]]) -> int:
    result = 0
    for a, b in data:
        start_a, end_a = a
        start_b, end_b = b
        if start_a <= end_b and end_a >= start_b:
            result += 1

    return result


if __name__ == "__main__":
    problem_input = get_problem_input("004.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {first_part(problem_input) == 562}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {second_part(problem_input) == 2585}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
