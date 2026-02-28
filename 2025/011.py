import time
from collections import defaultdict, deque


def get_problem_input(filename: str) -> dict[str, list[str]]:
    with open(filename, mode="r", encoding="utf-8") as file:
        graph = defaultdict(list)
        for line in file:
            line = line.strip().replace(":", "")
            origin = line.split()
            graph[origin[0]].extend(origin[1:])

    return dict(graph)


def count_paths_dag(graph, start, end):
    # 1. Compute indegrees
    indegree = defaultdict(int)
    for u in graph:
        for v in graph[u]:
            indegree[v] += 1

    # 2. Topological sort (Kahn's algorithm)
    queue = deque([node for node in graph if indegree[node] == 0])
    topo = []

    while queue:
        u = queue.popleft()
        topo.append(u)
        for v in graph[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)

    # 3. DP array
    paths = defaultdict(int)
    paths[start] = 1

    # 4. Process nodes in topological order
    for u in topo:
        for v in graph[u]:
            paths[v] += paths[u]
    return paths[end]


from collections import defaultdict, deque


def count_paths_dag_with_mask(graph, start, end, required):
    # Map required nodes to bit positions
    req_index = {node: i for i, node in enumerate(required)}
    FULL_MASK = (1 << len(required)) - 1

    # 1. Compute indegrees
    indegree = defaultdict(int)
    for u in graph:
        for v in graph[u]:
            indegree[v] += 1

    # 2. Topological sort (Kahn's algorithm)
    queue = deque([node for node in graph if indegree[node] == 0])
    topo = []

    while queue:
        u = queue.popleft()
        topo.append(u)
        for v in graph[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)

    # 3. DP: paths[node][mask]
    paths = defaultdict(lambda: defaultdict(int))

    # Initial mask
    start_mask = 0
    if start in req_index:
        start_mask |= 1 << req_index[start]

    paths[start][start_mask] = 1

    # 4. Process nodes in topological order
    for u in topo:
        for mask, count in paths[u].items():
            for v in graph[u]:
                new_mask = mask
                if v in req_index:
                    new_mask |= 1 << req_index[v]
                paths[v][new_mask] += count

    # 5. Sum paths that reached end with all required nodes
    return paths[end][FULL_MASK]


def first_part(graph: dict[str, list[str]]) -> int:
    graph["out"] = []
    return count_paths_dag(graph, "you", "out")


def second_part(graph: dict[str, list[str]]) -> int:
    return count_paths_dag_with_mask(graph, "svr", "out", ["dac", "fft"])


if __name__ == "__main__":
    problem_input = get_problem_input(__file__.replace(".py", ".txt"))
    print("First Part")
    start = time.perf_counter_ns()
    solution = first_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 5316572080628}")
    print("===========")
    print("Second Part")
    start = time.perf_counter_ns()
    solution = second_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 11299263623062}")
    print("===========", end="")
