import itertools
import string
import time


def get_problem_input(filename: str) -> list[str]:
    with open(filename, "r", encoding="utf-8") as file:
        return [line.strip() for line in file]


def first_part(data: list[str]) -> int:
    result = 0
    for entry in data:
        split = len(entry) // 2
        value = set(entry[:split]).intersection(entry[split:]).pop()
        result += string.ascii_letters.index(value) + 1

    return result


def second_part(data: list[str]) -> int:
    # Recipe straight out of the documentation
    def batched(iterable, n):
        it = iter(iterable)
        while batch := list(itertools.islice(it, n)):
            yield batch

    result = 0
    for a, b, c in batched(data, 3):
        value = set(a).intersection(b).intersection(c).pop()
        result += string.ascii_letters.index(value) + 1

    return result


if __name__ == "__main__":
    problem_input = get_problem_input("003.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {first_part(problem_input) == 7917}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {second_part(problem_input) == 2585}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
