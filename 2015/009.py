import re
from collections import defaultdict


def solution():
    # This is a graph problem
    # Input is stored as a graph
    with open("009.txt", "r") as f:
        graph = defaultdict(lambda: dict())
        for line in f:
            m = re.search("(\\S+) to (\\S+) = (\\d+)", line.strip())
            u, v, cost = m.group(1), m.group(2), m.group(3)
            graph[u][v] = int(cost)
            graph[v][u] = int(cost)

    # We need to find the lowest cost Hamiltonian path
    # This can be solved with backtracking and stopping early when the cost has reached the known minimum
    def first_part():
        shortest_route = [10**12]

        def find_path(path=None, solutions=None):
            if solutions is None:
                solutions = list()
                path = list()

            # If we have visited all the cities
            if sorted({t[0] for t in path}) == sorted(graph.keys()):
                solutions.append(list(path))
                current_cost = sum(y for x, y in path)
                if current_cost < shortest_route[0]:
                    shortest_route.pop()
                    shortest_route.append(current_cost)
                return

            # If we have repeated cities, it's an invalid route
            if len(path) != len(set(path)):
                return

            # If the current cost is already larger than the shortest, stop
            if sum(y for x, y in path) > shortest_route[0]:
                return

            for destinations in graph.get(path[-1][0]):
                path.append((destinations, graph[path[-1][0]][destinations]))
                find_path(path, solutions)
                path.pop()

            return solutions

        # We will need to start at every city
        for city in graph:
            find_path([(city, 0)], list())

        return shortest_route.pop()

    # Since the city graph is fully connected, we can use greedy backtracking
    # to get the longest possible route
    # We still need to check each possible starting city because the route
    # will never have it as a destination, possibly missing out on a larger cost
    def second_part():
        longest_route = [-1]

        def find_path(path=None, solutions=None):
            def greedy_destination(d, visited):
                candidates = list()
                greedy_cost = -1
                for location, travel_cost in d.items():
                    if travel_cost >= greedy_cost and location not in visited:
                        greedy_cost = travel_cost
                        candidates.append((location, travel_cost))
                return candidates

            if solutions is None:
                solutions = list()
                path = list()

            # If we have repeated cities, it's an invalid route
            if len(path) != len(set(t[0] for t in path)):
                return

            # If we have visited all the cities
            if sorted({t[0] for t in path}) == sorted(graph.keys()):
                solutions.append(list(path))
                current_cost = sum(y for x, y in path)
                if current_cost > longest_route[0]:
                    longest_route.pop()
                    longest_route.append(current_cost)
                return

            # We want to be greedy and only append the highest cost locations
            # that have not been visited yet!
            for c in greedy_destination(graph.get(path[-1][0]), {t[0] for t in path}):
                path.append(c)
                find_path(path, solutions)
                path.pop()

            return solutions

        # We will need to start at every city
        for city in graph:
            find_path([(city, 0)], list())

        return longest_route.pop()

    return second_part()


if __name__ == "__main__":
    print(solution())
