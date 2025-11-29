import itertools
import time
from collections import defaultdict


def get_problem_input(
    filename: str,
) -> tuple[dict[tuple[int, int], list[tuple[int, int]]], tuple[int, int]]:
    with open(filename, mode="r", encoding="utf-8") as file:
        nodes = defaultdict(list)
        for y, row in enumerate(line.strip() for line in file):
            for x, column in enumerate(row):
                if column != ".":
                    nodes[column].append((x, y))
        return dict(nodes), (x, y)


def first_part(
    surveillance: tuple[dict[tuple[int, int], list[tuple[int, int]]], tuple[int, int]],
) -> int:
    nodes, size = surveillance
    max_x, max_y = size
    # For the first part, this is basically doing some calculations.
    # Between every two nodes there is a straight line, so two anti-nodes
    # And the anti-nodes are at twice the distance that the antennas are between themselves.
    locations = set()
    for frequency, nodes in nodes.items():
        for alpha, beta in itertools.combinations(nodes, r=2):
            # Calculate the direction vector
            x, y = beta[0] - alpha[0], beta[1] - alpha[1]
            # The points will be adding this to beta and subtracting from alpha
            locations.add((beta[0] + x, beta[1] + y))
            x, y = alpha[0] - beta[0], alpha[1] - beta[1]
            locations.add((alpha[0] + x, alpha[1] + y))

    return len([1 for x, y in locations if 0 <= x <= max_x and 0 <= y <= max_y])


def second_part(
    surveillance: tuple[dict[tuple[int, int], list[tuple[int, int]]], tuple[int, int]],
) -> int:
    nodes, size = surveillance
    max_x, max_y = size
    # For the first part, this is basically doing some calculations.
    # Between every two nodes there is a straight line, so two anti-nodes
    # And the anti-nodes are at twice the distance that the antennas are between themselves.
    locations = set()
    for frequency, nodes in nodes.items():
        for alpha, beta in itertools.combinations(nodes, r=2):
            # Calculate the direction vector
            x, y = beta[0] - alpha[0], beta[1] - alpha[1]
            new_dot = alpha
            while True:
                new_dot = new_dot[0] + x, new_dot[1] + y
                if 0 <= new_dot[0] <= max_x and 0 <= new_dot[1] <= max_y:
                    locations.add(new_dot)
                else:
                    break

            x, y = alpha[0] - beta[0], alpha[1] - beta[1]
            new_dot = beta
            while True:
                new_dot = new_dot[0] + x, new_dot[1] + y
                if 0 <= new_dot[0] <= max_x and 0 <= new_dot[1] <= max_y:
                    locations.add(new_dot)
                else:
                    break

    return len(locations)


if __name__ == "__main__":
    problem_input = get_problem_input(__file__.replace(".py", ".txt"))
    print("First Part")
    start = time.perf_counter_ns()
    solution = first_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 5512534574980}")
    print("===========")
    print("Second Part")
    start = time.perf_counter_ns()
    solution = second_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 328790210468594}")
    print("===========", end="")
