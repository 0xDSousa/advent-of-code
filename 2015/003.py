import time
from collections import defaultdict


def get_input():
    with open("003.txt", "r", encoding="utf-8") as file:
        data = file.readline().strip()

    return data


def first_part(data):
    presents = defaultdict(lambda: 0)
    x, y = 0, 0
    presents[(x, y)] += 1
    for char in data:
        if char == "^":
            y += 1
        elif char == "<":
            x -= 1
        elif char == ">":
            x += 1
        elif char == "v":
            y -= 1
        presents[(x, y)] += 1

    return len(presents)


def second_part(data):
    presents = defaultdict(lambda: 0)
    x, y = 0, 0
    p, q = 0, 0
    presents[(x, y)] += 2
    # Now we alternate using mod 2
    for index, char in enumerate(data):
        if char == "^":
            if index % 2:
                q += 1
            else:
                y += 1
        elif char == "<":
            if index % 2:
                p -= 1
            else:
                x -= 1
        elif char == ">":
            if index % 2:
                p += 1
            else:
                x += 1
        elif char == "v":
            if index % 2:
                q -= 1
            else:
                y -= 1
        if index % 2:
            presents[(p, q)] += 1
        else:
            presents[(x, y)] += 1

    return len(presents)


if __name__ == "__main__":
    problem = get_input()
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem)}")
    end = time.perf_counter_ns()
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    # Known solution
    assert first_part(problem) == 2081
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem)}")
    end = time.perf_counter_ns()
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
    # Known solution
    assert second_part(problem) == 2341
