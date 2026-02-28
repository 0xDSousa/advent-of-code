import functools
import operator
import time
from collections import defaultdict


def get_problem_input(filename: str) -> dict[int, list[int]]:
    with open(filename, mode="r", encoding="utf-8") as file:
        problems = defaultdict(list)
        for line in file.readlines():
            entries = line.strip().split()
            for i, n in enumerate(entries):
                problems[i].append(n)
        return problems


def first_part(problems: dict[int, list[int]]) -> int:
    result = 0
    for problem in problems.values():
        op = problem[-1]
        if op == "+":
            result += sum(map(int, problem[:-1]))
        elif op == "*":
            result += functools.reduce(operator.mul, map(int, problem[:-1]))

    return result


def second_part(recipes: tuple[list[tuple[int, int]], list[int]]) -> int:
    with open("006.txt", mode="r", encoding="utf-8") as file:
        data = [list(line.replace("\n", "")) for line in file]

    max_length = len(max(data, key=len))
    # Pad the rows
    for row in data:
        row.extend(["" for _ in range(max_length - len(row))])

    result = 0

    ops = list(reversed([x for x in data[-1] if x.strip()]))

    stack = []

    for column in range(len(data[0])):
        try:
            n = int("".join([row[column] for row in data[:-1]]))
            stack.append(n)
        except ValueError:  # Blank column
            op = ops.pop()
            if op == "+":
                result += sum(map(int, stack))
            elif op == "*":
                result += functools.reduce(operator.mul, map(int, stack))
            stack = []

    op = ops.pop()
    if op == "+":
        result += sum(map(int, stack))
    elif op == "*":
        result += functools.reduce(operator.mul, map(int, stack))

    return result


if __name__ == "__main__":
    problem_input = get_problem_input(__file__.replace(".py", ".txt"))
    print("First Part")
    start = time.perf_counter_ns()
    solution = first_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 5316572080628}")
    print("===========")
    print("Second Part")
    start = time.perf_counter_ns()
    solution = second_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 11299263623062}")
    print("===========", end="")
