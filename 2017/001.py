def get_problem_input(filename: str) -> str:
    with open(filename, mode="r", encoding="utf-8") as file:
        return file.readline().strip()


def first_part(data: str) -> int:
    value = 0
    for i in range(len(data)):
        if data[i] == data[(i + 1) % len(data)]:
            value += int(data[i])
    return value


def second_part(data):
    value = 0
    halfway = len(data) // 2
    for i in range(len(data)):
        if data[i] == data[(i + halfway) % len(data)]:
            value += int(data[i])
    return value


if __name__ == "__main__":
    import time
    from pathlib import Path

    problem_input = get_problem_input(f"{Path(__file__).stem}.txt")
    print("First Part")
    start = time.perf_counter_ns()
    solution = first_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 1341}")
    print("===========")
    print("Second Part")
    start = time.perf_counter_ns()
    solution = second_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 1348}", end="")
