import time

import networkx as nx


def get_problem_input(
    filename: str,
) -> dict[tuple[int, int], tuple[int, int]]:
    with open(filename, "r", encoding="utf-8") as file:
        data = []
        for line in file:
            line = (
                line.strip()
                .replace("Valve ", "")
                .replace(" has flow rate=", ", ")
                .replace("; tunnels lead to valves", ",")
                .replace("; tunnels lead to valve", ", ")
                .replace("; tunnel leads to valve", ", ")
            )

            origin, flow, *points = line.split(", ")
            data.append((origin, flow, points))

        return data


def first_part(data) -> int:
    G = nx.DiGraph()
    for entry in data:
        origin, flow, points = entry
        for p in points:
            G.add_edge(origin, p, capacity=int(flow))

    flow_value = nx.maximum_flow_value(G, "BB", "JJ")

    print(flow_value)


def second_part(data: dict[tuple[int, int], tuple[int, int]]) -> int:
    pass


if __name__ == "__main__":
    problem_input = get_problem_input("016.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {first_part(problem_input) == 4582667}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem_input)}")
    end = time.perf_counter_ns()
    # print(f"Correct: {second_part(problem_input) == 5293066988627}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
