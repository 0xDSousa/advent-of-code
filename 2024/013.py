import re
import time


def get_problem_input(filename: str) -> list[list[tuple[int, int]]]:
    with open(filename, mode="r", encoding="utf-8") as file:
        machines = []
        a_button = re.compile(r"Button A: X\+(\d+), Y\+(\d+)")
        b_button = re.compile(r"Button B: X\+(\d+), Y\+(\d+)")
        prize = re.compile(r"Prize: X=(\d+), Y=(\d+)")
        tmp = []
        for line in [line.strip() for line in file if line.strip()]:
            a = a_button.match(line)
            if a is not None:
                tmp.append((int(a.group(1)), int(a.group(2))))
                continue
            b = b_button.match(line)
            if b is not None:
                tmp.append((int(b.group(1)), int(b.group(2))))
                continue
            p = prize.match(line)
            if p is not None:
                tmp.append((int(p.group(1)), int(p.group(2))))
                machines.append(tmp)
                tmp = []
        if tmp:
            machines.append(tmp)
        return machines


def first_part(machines: list[list[tuple[int, int]]]) -> int:
    tokens = 0
    for machine in machines:
        x, y = 0, 0
        a_button, b_button, prize = machine
        # Basic check, can we get to the prize?
        if (
            a_button[0] * 100 + b_button[0] * 100 < prize[0]
            or a_button[1] * 100 + b_button[1] * 100 < prize[1]
        ):
            print("NOPE")
            continue  # No way to reach it

    return tokens


def second_part(machines: list[list[tuple[int, int]]]) -> int:
    pass


if __name__ == "__main__":
    problem_input = get_problem_input(__file__.replace(".py", ".txt"))
    print("First Part")
    start = time.perf_counter_ns()
    solution = first_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 224438715}")
    print("===========")
    print("Second Part")
    start = time.perf_counter_ns()
    solution = second_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 328790210468594}")
    print("===========", end="")
