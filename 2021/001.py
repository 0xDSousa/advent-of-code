import time


def get_problem_input(filename: str) -> list[int]:
    with open(filename, "r", encoding="utf-8") as file:
        data = list(map(int, file.readlines()))

    return data


def first_part(data: list[int]) -> int:
    previous = data[0]
    count = 0

    for entry in data[1:]:
        count = count + 1 if entry > previous else count
        previous = entry

    return count


def second_part(data: list[int]) -> int:
    window_count = 0
    i = 0
    baseline = sum(data[i : i + 3])
    while i < len(data):
        entry = sum(data[i : i + 3])
        window_count = window_count + 1 if entry > baseline else window_count
        baseline = entry
        i += 1

    return window_count


if __name__ == "__main__":
    problem_input = get_problem_input("001.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {first_part(problem_input) == 1215}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {second_part(problem_input) == 1150}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
