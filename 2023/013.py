import itertools
import time


def get_problem_input(filename):
    with open(filename, "r", encoding="utf-8") as file:
        patterns = []
        tmp = []
        for line in file:
            if line.strip():
                tmp.append(list(line.strip()))
            elif tmp:
                patterns.append(tmp)
                tmp = []
        patterns.append(tmp)
        return patterns


def find_vertical_reflection(notes: list[list[str]]):
    # Vertical reflections need to start with two identical rows
    for a, b in itertools.pairwise(notes):
        if a == b:
            print("Found one")
            print(a)
            print(b)


def first_part(data) -> int:
    for n in data:
        find_vertical_reflection(n)


def second_part(data) -> int:
    pass


if __name__ == "__main__":
    problem_input = get_problem_input("013.txt")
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
