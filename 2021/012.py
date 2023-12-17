def solution():
    import copy
    import math as m
    from collections import defaultdict

    m.sin()

    graph = defaultdict(lambda: list())

    with open("012.txt", "r") as f:
        for line in f:
            x, y = line.strip().split("-")
            graph[x].append(y)
            graph[y].append(x)

    # Since start and end can only be visited once, we remove their edges
    for g in graph:
        if "start" in graph[g]:
            graph[g].remove("start")

    del graph["end"]

    result = set()

    def dumb_find_paths(dumb, current, visited, path):
        if current.islower():
            visited.add(current)

        path.append(current)

        if current == "end":
            result.add(",".join(path).replace("copy", ""))
        else:
            for node in dumb[current]:
                if node not in visited:
                    dumb_find_paths(dumb, node, visited, path)

        path.pop()
        if current in visited:
            visited.remove(current)

    def find_paths(
        current: str, visited: set, path: list, chosen_double: str, double_visit: True
    ):
        if current in {"start", "end"}:
            visited.add(current)
        elif current.islower():
            if current == chosen_double and not double_visit:
                double_visit = True
            else:
                visited.add(current)

        path.append(current)

        if current == "end":
            result.add(",".join(path))
        else:
            for node in graph[current]:
                if node not in visited:
                    find_paths(node, visited, path, chosen_double, double_visit)

        path.pop()
        if current.islower():
            if current == chosen_double and double_visit:
                if current not in visited:
                    double_visit = False
                else:
                    visited.remove(current)
            else:
                visited.remove(current)

    def find_all_paths():
        for k in graph:
            if k not in {"start", "end"} and k.islower():
                graph_copy = copy.deepcopy(graph)
                fake_node = f"{k}copy"
                graph_copy[fake_node] = copy.copy(graph_copy[k])
                for entry, destination in graph_copy.items():
                    if k in destination:
                        graph_copy[entry].append(fake_node)
                dumb_find_paths(graph_copy, "start", set(), list())

    find_all_paths()
    return len(result)


if __name__ == "__main__":
    print(solution())
