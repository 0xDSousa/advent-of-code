import functools
import operator
import time
from collections import defaultdict


def get_problem_input(filename):
    data = defaultdict(dict)
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            game, cubes = line.strip().split(":")
            _, index = game.split(" ")
            plays = cubes.strip().split(";")
            for play in plays:
                drops = play.split(",")
                for drop in drops:
                    number, color = drop.strip().split(" ")
                    if data[index].get(color):
                        data[index][color] = max(data[index][color], int(number))
                    else:
                        data[index][color] = int(number)
    return data


def first_part(calibration: dict[dict[str, int]]) -> int:
    value = 0
    cap = {
        "red": 12,
        "green": 13,
        "blue": 14,
    }
    for game, cubes in calibration.items():
        for c, n in cap.items():
            if cubes.get(c) > n:
                break
        else:
            value += int(game)

    return value


def second_part(calibration: dict[dict[str, int]]) -> int:
    value = 0
    for game, cubes in calibration.items():
        value += functools.reduce(operator.mul, cubes.values())

    return value


if __name__ == "__main__":
    problem_input = get_problem_input("002.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {first_part(problem_input) == 56465}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {second_part(problem_input) == 1150}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
