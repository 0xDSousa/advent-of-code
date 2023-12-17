import itertools
import time


def get_problem_input(filename):
    with open(filename, "r", encoding="utf-8") as file:
        data = []
        for line in file:
            data.append(list(map(int, line.strip().split())))
        return data


def get_differences(row: list[int]) -> list[int]:
    return [y - x for (x, y) in itertools.pairwise(row)]


def find_row(row: list[int]) -> int:
    # If all the numbers are the same, the next row will be all zeros
    # So we return the last element of the row to be summed by the row above
    if len(set(row)) == 1:
        return row[-1]

    return find_row(get_differences(row)) + row[-1]


def find_row_backwards(row: list[int]) -> int:
    if len(set(row)) == 1:
        return row[0]

    return row[0] - find_row_backwards(get_differences(row))


def first_part(data) -> int:
    value = 0
    for measure in data:
        value += find_row(measure)

    return value


def second_part(data) -> int:
    value = 0
    for measure in data:
        value += find_row_backwards(measure)
    return value


if __name__ == "__main__":
    problem_input = get_problem_input("009.txt")
    print("First Part")
    start = time.perf_counter_ns()
    solution = first_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 1842168671}")
    print("===========")
    print("Second Part")
    start = time.perf_counter_ns()
    solution = second_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 903}")
