import time


def get_problem_input(filename: str) -> list[list[str]]:
    with open(filename, mode="r", encoding="utf-8") as file:
        return [list(line.strip()) for line in file]


def first_part(manifold: list[list[str]]) -> int:
    splits = 0
    beams = set()
    x, y = manifold[0].index("S"), 0
    # Create the first beam
    beams.add((x, y + 1))
    for row in manifold[1:]:
        tmp = set()
        while beams:
            x, y = beams.pop()
            try:
                if manifold[y + 1][x] == "^":
                    # Split the beam
                    tmp.add((x + 1, y + 1))
                    tmp.add((x - 1, y + 1))
                    splits += 1
                else:
                    tmp.add((x, y + 1))
            except IndexError:
                continue
        beams = tmp
    return splits


def second_part(manifold: list[list[str]]) -> int:
    from collections import defaultdict, deque

    timelines = 0

    # Conver the manifold into a graph
    beams = set()
    x, y = manifold[0].index("S"), 0
    # Create the first beam
    graph = defaultdict(list)
    beams.add((x, y))
    for _ in manifold[1:]:
        tmp = set()
        while beams:
            x, y = beams.pop()
            try:
                if manifold[y + 1][x] == "^":
                    # Split the beam
                    tmp.add((x + 1, y + 1))
                    tmp.add((x - 1, y + 1))
                    graph[(x, y)].append((x + 1, y + 1))
                    graph[(x, y)].append((x - 1, y + 1))
                else:
                    graph[(x, y)].append((x, y + 1))
                    tmp.add((x, y + 1))
            except IndexError:
                continue
        beams = tmp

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

    # See how many get to the last row
    for index, column in enumerate(manifold[-1]):
        timelines += count_paths_dag(
            graph, (manifold[0].index("S"), 0), (index, len(manifold) - 1)
        )

    return timelines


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
