import itertools
import re
import time
from collections import defaultdict
from pathlib import Path


def get_problem_input(filename):
    with open(filename, "r", encoding="utf-8") as file:
        data = defaultdict(lambda: dict())
        for line in file:
            m = re.search(
                "(\\S+) would (\\S+) (\\d+) happiness units by sitting next to (\\S+).",
                line.strip(),
            )
            happiness = int(m.group(3))
            if m.group(2) == "lose":
                happiness *= -1
            data[m.group(1)][m.group(4)] = happiness

        return dict(data)


def calculate_happiness(seating, mapping) -> int:
    # Consider a table as an array and the last person in the array sits with the first
    delta = 0
    for i in range(len(seating)):
        delta += mapping[seating[i]][seating[i - 1]]
        delta += mapping[seating[i]][seating[(i + 1) % len(seating)]]

    return delta


def first_part(data) -> int:
    people = data.keys()
    optimal_value = -1
    for permutation in itertools.permutations(people):
        optimal_value = max(optimal_value, calculate_happiness(permutation, data))

    return optimal_value


def second_part(data) -> int:
    # Add oneself
    for key in data:
        data[key]["You"] = 0

    data["You"] = {key: 0 for key in data.keys()}

    people = data.keys()

    optimal_value = -1
    for permutation in itertools.permutations(people):
        optimal_value = max(optimal_value, calculate_happiness(permutation, data))

    return optimal_value


if __name__ == "__main__":
    problem_input = get_problem_input(f"{Path(__file__).stem}.txt")
    print("First Part")
    start = time.perf_counter_ns()
    solution = first_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 664}")
    print("===========")
    print("Second Part")
    start = time.perf_counter_ns()
    solution = second_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 640}")
