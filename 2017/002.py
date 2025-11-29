def get_problem_input(filename: str) -> list[list[int]]:
    with open(filename, mode="r", encoding="utf-8") as file:
        return [list(map(int, line.strip().split())) for line in file]


def first_part(data: list[list[int]]) -> int:
    value = 0
    for row in data:
        value += max(row) - min(row)

    return value


def second_part(data):
    def find_divisible_values(target_row: list[int]) -> int:
        for i, p in enumerate(target_row):
            for q in target_row[i + 1 :]:
                if q % p == 0:
                    return q // p

    value = 0

    for row in data:
        value += find_divisible_values(sorted(row))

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
    print(f"Correct: {solution == 58975}")
    print("===========")
    print("Second Part")
    start = time.perf_counter_ns()
    solution = second_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 1348}", end="")
