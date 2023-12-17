import re
import time


def get_problem_input(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return [line.strip() for line in file]


def first_part(calibration: list[str]) -> int:
    value = 0
    for entry in calibration:
        entry = re.sub("[A-Za-z]", "", entry)
        value += int(f"{entry[0]}{entry[-1]}")

    return value


def second_part(calibration: list[str]):
    value = 0
    for entry in calibration:
        entry = re.sub("nine", "nine9nine", entry)
        entry = re.sub("eight", "eight8eight", entry)
        entry = re.sub("seven", "seven7seven", entry)
        entry = re.sub("six", "six6six", entry)
        entry = re.sub("five", "five5five", entry)
        entry = re.sub("four", "four4four", entry)
        entry = re.sub("three", "three3three", entry)
        entry = re.sub("two", "two2two", entry)
        entry = re.sub("one", "one1one", entry)
        entry = re.sub("[A-Za-z]", "", entry)
        value += int(f"{entry[0]}{entry[-1]}")

    return value


if __name__ == "__main__":
    problem_input = get_problem_input("001.txt")
    print("First Part")
    start = time.perf_counter_ns()
    solution = first_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 56465}")
    print("===========")
    print("Second Part")
    start = time.perf_counter_ns()
    solution = second_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 55902}", end="")
