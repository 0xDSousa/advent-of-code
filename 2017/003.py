def get_problem_input(filename: str) -> int:
    with open(filename, mode="r", encoding="utf-8") as file:
        return int(file.readline().strip())


def first_part(data: int) -> int:
    # Pattern is (inner side * 4) + 4 corners
    # The distance is how many rings we have added + how far away from the center of the side we are
    # This yields to simulation
    counter = 1
    distance = 0
    inner_side = 1
    while counter != data:
        for _ in range(inner_side-1)
        counter += 1
        inner_side+=3

def second_part(data: int) -> int:
    pass


if __name__ == "__main__":
    import time
    from pathlib import Path

    problem_input = get_problem_input(f'{Path(__file__).stem}.txt')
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
    print(f"Correct: {solution == 1348}", end='')
