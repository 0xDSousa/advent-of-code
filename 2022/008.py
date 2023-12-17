import itertools
import time


def get_problem_input(
    filename: str,
) -> list[list[int]]:
    with open(filename, "r", encoding="utf-8") as file:
        return [[int(x) for x in line.strip()] for line in file]


def first_part(data: list[list[int]]) -> int:
    width, height = len(data[0]), len(data)
    result = 0
    for y, row in enumerate(data):
        for x, value in enumerate(row):
            if x == 0 or y == 0 or x >= width or y >= width:
                result += 1
                continue
            # Get all elements to the left
            left = row[:x]
            if all(map(lambda t: t < value, left)):
                result += 1
                continue

            # Get all elements to the right
            right = row[x + 1 :]
            if all(map(lambda t: t < value, right)):
                result += 1
                continue

            # Get all elements above
            up = [r[x] for r in data[:y]]
            if all(map(lambda t: t < value, up)):
                result += 1
                continue

            # Get all elements below
            down = [r[x] for r in data[y + 1 :]]
            if all(map(lambda t: t < value, down)):
                result += 1
                continue

    return result


def second_part(data: list[str]) -> int:
    width, height = len(data[0]), len(data)
    scenic_score = -1
    for y, row in enumerate(data):
        for x, value in enumerate(row):
            if x == 0 or y == 0 or x >= width or y >= width:
                continue

            left = row[:x][::-1]
            right = row[x + 1 :]
            up = [r[x] for r in data[:y]][::-1]
            down = [r[x] for r in data[y + 1 :]]

            score = 1

            for direction in [left, right, up, down]:
                tmp = sum(
                    1 for _ in itertools.takewhile(lambda t: t < value, direction)
                )
                if tmp and tmp != len(direction):
                    tmp += 1
                score *= tmp

            scenic_score = max(score, scenic_score)

    return scenic_score


if __name__ == "__main__":
    problem_input = get_problem_input("008.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {first_part(problem_input) == 1681}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {second_part(problem_input) == 1}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
