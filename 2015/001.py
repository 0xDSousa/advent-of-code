import time
from collections import Counter


def get_problem_input(filename: str) -> str:
    with open(filename, mode="r", encoding="utf-8") as file:
        return file.readline().strip()


def first_part(directions: str) -> int:
    # Simple difference between how many floors you go up and down
    counter = Counter(directions)
    return counter["("] - counter[")"]


def second_part(directions: str) -> int:
    floor = 0
    for index, char in enumerate(directions, start=1):
        if char == "(":
            floor += 1
        else:
            floor -= 1
        if floor < 0:
            return index

    return -1


if __name__ == "__main__":
    problem_input = get_problem_input(__file__.replace(".py", ".txt"))
    print("===========")
    print("First Part")
    start = time.perf_counter_ns()
    solution = first_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {'Yes' if solution == 280 else 'No'}")
    print("===========")
    print("Second Part")
    start = time.perf_counter_ns()
    solution = second_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {'Yes' if solution == 1797 else 'No'}")
    print("===========", end="")
