import time


def get_problem_input(filename: str) -> list[tuple[int, list[int]]]:
    with open(filename, mode="r", encoding="utf-8") as file:
        data = [line.strip() for line in file]
        operations = []
        for line in data:
            dot = line.index(":")
            result = int(line[:dot])
            values = list(map(int, line[dot + 2 :].split(" ")))
            operations.append((result, values))

        return operations


def operand_tester(operands: list[int], value: int, index: int, goal: int) -> int:
    # We can make it
    if value > goal:
        return 0

    if value == goal:
        return 1

    if index >= len(operands):
        return 0

    return operand_tester(
        operands, value + operands[index], index + 1, goal
    ) + operand_tester(operands, value * operands[index], index + 1, goal)


def operand_tester_plus(operands: list[int], value: int, index: int, goal: int) -> int:
    # We are over, bail out
    if value > goal:
        return 0  # False
    # We made it!
    if value == goal:
        return 1  # True

    if index >= len(operands):
        return 0  # False

    return (
        operand_tester_plus(operands, value + operands[index], index + 1, goal)
        + operand_tester_plus(operands, value * operands[index], index + 1, goal)
        + operand_tester_plus(
            operands, int(f"{value}{operands[index]}"), index + 1, goal
        )
    )


def first_part(operations: list[tuple[int, list[int]]]) -> int:
    result = 0

    for target, operands in operations:
        if operand_tester(operands, operands[0], 1, target):
            result += target

    return result


def second_part(operations: list[tuple[int, list[int]]]) -> int:
    result = 0

    failed = []

    for target, operands in operations:
        if operand_tester(operands, operands[0], 1, target):
            result += target
        else:
            failed.append((target, operands))

    for target, operands in failed:
        if operand_tester_plus(operands, operands[0], 1, target):
            result += target

    return result


if __name__ == "__main__":
    problem_input = get_problem_input(__file__.replace(".py", ".txt"))
    print("First Part")
    start = time.perf_counter_ns()
    solution = first_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 5512534574980}")
    print("===========")
    print("Second Part")
    start = time.perf_counter_ns()
    solution = second_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 328790210468594}")
    print("===========", end="")
