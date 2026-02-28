import time


def get_problem_input(filename: str) -> list[tuple[str, int]]:
    with open(filename, mode="r", encoding="utf-8") as file:
        data = []
        for line in file:
            instructions = line.strip()
            data.append((instructions[0], int(instructions[1:])))
        return data


def first_part(instructions: list[tuple[str, int]]) -> int:
    result = 0
    dial = 50
    for direction, number in instructions:
        if direction == "L":
            dial = (dial - number) % 100
        else:
            dial = (dial + number) % 100
        if dial == 0:
            result += 1

    return result


def second_part(instructions: list[tuple[str, int]]) -> int:
    result = 0
    dial = 50
    for direction, number in instructions:
        if number > 100:
            result += number // 100
            number %= 100
        if direction == "L":
            if dial != 0 and dial - number < 0:
                result += 1
            dial = (dial - number) % 100
        else:
            if dial != 0 and dial + number > 100:
                result += 1
            dial = (dial + number) % 100
        if dial == 0:
            result += 1

    return result


if __name__ == "__main__":
    problem_input = get_problem_input(__file__.replace(".py", ".txt"))
    print("First Part")
    start = time.perf_counter_ns()
    solution = first_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 962}")
    print("===========")
    print("Second Part")
    start = time.perf_counter_ns()
    solution = second_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 5782}")
    print("===========", end="")
