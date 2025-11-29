import time


def get_problem_input(filename: str) -> list[list[int]]:
    with open(filename, mode="r", encoding="utf-8") as file:
        return [list(map(int, line.strip().split())) for line in file]


def first_part(values: list[list[int]]) -> int:
    # A list with n results will have n-1 differences
    result = 0
    for row in values:
        anchor = row[0]
        diffs = []
        for number in row[1:]:
            diffs.append(number - anchor)
            anchor = number

        if (
            all(map(lambda x: x > 0, diffs)) or all(map(lambda x: x < 0, diffs))
        ) and all(map(lambda x: 0 < abs(x) < 4, diffs)):
            result += 1

    return result


def second_part(values: list[list[int]]) -> int:
    # A list with n results will have n-1 differences
    result = 0
    # Doing this in the dumbest way possible
    for row in values:
        anchor = row[0]
        diffs = []
        for number in row[1:]:
            diffs.append(number - anchor)
            anchor = number

        positive = list(map(lambda x: x > 0, diffs))
        negative = list(map(lambda x: x < 0, diffs))
        strikes = list(map(lambda x: 0 < abs(x) < 4, diffs))

        if (all(positive) or all(negative)) and all(strikes):
            result += 1
            continue

        for i in range(len(row)):
            altered = list(row)
            del altered[i]

            anchor = altered[0]
            diffs = []
            for number in altered[1:]:
                diffs.append(number - anchor)
                anchor = number

            positive = list(map(lambda x: x > 0, diffs))
            negative = list(map(lambda x: x < 0, diffs))
            strikes = list(map(lambda x: 0 < abs(x) < 4, diffs))

            if (all(positive) or all(negative)) and all(strikes):
                result += 1
                break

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
