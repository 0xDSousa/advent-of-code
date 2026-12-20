import itertools
import time
from collections import defaultdict, deque


def get_problem_input(filename: str) -> tuple[str,dict[str,deque[int]]]:
    with open(filename, mode="r", encoding="utf-8") as file:
        instructions = file.readline()
        data = defaultdict(deque)
        for index,char in enumerate(instructions):
            data[char].append(index)

        return (instructions,dict(data.items()))

def first_part(program:tuple[str,dict[str,deque[int]]]) -> int:
    # Start at a red waypoint
    instructions,data = program
    location = data["r"].popleft()
    distance = 0

    while location<=len(instructions):
        # Advance the robot
        location+=1
        next_waypoint = instructions[location]

        target = data[next_waypoint].popleft()
        while target < location:
            target = data[next_waypoint].popleft()
        distance += abs(target - location)

    return distance

def second_part(program:dict[str,deque[int]]) -> int:
    pass

if __name__ == "__main__":
    problem_input = get_problem_input(__file__.replace(".py", ".txt"))
    print("First Part")
    start = time.perf_counter_ns()
    solution = first_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 13108371860}")
    print("===========")
    print("Second Part")
    start = time.perf_counter_ns()
    solution = second_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 22471660255}")
    print("===========", end="")
