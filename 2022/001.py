import time


def get_problem_input(filename: str) -> list[int]:
    with open(filename, "r", encoding="utf-8") as file:
        data = []
        tmp = 0
        for line in file:
            if line.strip():
                tmp += int(line)
            else:
                data.append(tmp)
                tmp = 0

    return data


def first_part(data: list[int]) -> int:
    return max(data)


def second_part(data: list[int]) -> int:
    return sum(sorted(data)[-3:])


if __name__ == "__main__":
    problem_input = get_problem_input("001.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {first_part(problem_input) == 75622}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {second_part(problem_input) == 213159}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
