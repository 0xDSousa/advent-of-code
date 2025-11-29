import re
import time


def get_problem_input(filename: str) -> str:
    with open(filename, mode="r", encoding="utf-8") as file:
        return file.read().strip()


def first_part(command: str) -> int:
    result = 0

    expression = re.compile(r"mul\((\d+),(\d+)\)")
    matches = expression.findall(command)

    for match in matches:
        x, y = int(match[0]), int(match[1])
        result += x * y

    return result


def second_part(command: str) -> int:
    result = 0

    operations = []

    expression = re.compile(r"do\(\)|mul\((\d+),(\d+)\)|don't\(\)")

    for match in re.finditer(expression, command):
        operations.append(match.group(0))

    digits = re.compile(r"mul\((\d+),(\d+)\)")

    valid = 1

    for operation in operations:
        if operation == "do()":
            valid = 1
        elif operation == "don't()":
            valid = 0
        else:
            match = digits.match(operation)
            result += int(match.group(1)) * int(match.group(2)) * valid

    return result


if __name__ == "__main__":
    problem_input = get_problem_input(__file__.replace(".py", ".txt"))
    print("First Part")
    start = time.perf_counter_ns()
    solution = first_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 549}")
    print("===========")
    print("Second Part")
    start = time.perf_counter_ns()
    solution = second_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 23150395}")
    print("===========", end="")
