import itertools
import math
import time


def get_problem_input(filename):
    with open(filename, "r", encoding="utf-8") as file:
        data = {}
        instructions = file.readline().strip()
        # Discard a blank
        file.readline()
        for line in file:
            key, pairs = line.strip().split(" = ")
            left, right = pairs.replace("(", "").replace(")", "").split(", ")
            data[key] = (left, right)
    return instructions, data


def first_part(data) -> int:
    instructions, graph = data
    steps = 0
    location = "AAA"
    for instruction in itertools.cycle(instructions):
        if location == "ZZZ":
            return steps
        left, right = graph.get(location)
        if instruction == "L":
            location = left
        else:
            location = right
        steps += 1


def second_part(data) -> int:
    instructions, graph = data
    # Grab all starters
    starting_nodes = [key for key in graph.keys() if key.endswith("A")]

    # Figuring out their cycle lengths
    def cycle_finder(location: str) -> int:
        steps = 0
        for instruction in itertools.cycle(instructions):
            if location.endswith("Z"):
                return steps
            left, right = graph.get(location)
            if instruction == "L":
                location = left
            else:
                location = right
            steps += 1

    cycles = {cycle_finder(node) for node in starting_nodes}
    return math.lcm(*cycles)


if __name__ == "__main__":
    problem_input = get_problem_input("008.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {first_part(problem_input) == 16043}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {second_part(problem_input) == 15726453850399}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
