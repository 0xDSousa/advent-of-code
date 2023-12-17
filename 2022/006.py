import collections
import time


def get_problem_input(
    filename: str,
) -> list[str]:
    with open(filename, "r", encoding="utf-8") as file:
        return [line.strip() for line in file]


def first_part(data: list[str]) -> int:
    for entry in data:
        rolling = collections.deque(entry[:3])
        for index, char in enumerate(entry[3:]):
            rolling.append(char)
            if len(set(rolling)) == 4:
                return index + 4
            rolling.popleft()

    return -1


def second_part(data: list[str]) -> int:
    for entry in data:
        rolling = collections.deque(entry[:13])
        for index, char in enumerate(entry[13:]):
            rolling.append(char)
            if len(set(rolling)) == 14:
                return index + 14
            rolling.popleft()

    return -1


def main():
    problem_input = get_problem_input("006.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {first_part(problem_input) == 1538}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {second_part(problem_input) == 2315}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")


if __name__ == "__main__":
    main()
