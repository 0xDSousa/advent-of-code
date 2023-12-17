import copy
import heapq
import time


def get_problem_input(
    filename: str,
) -> dict[tuple[int, int], str]:
    with open(filename, "r", encoding="utf-8") as file:
        data = {}
        for y, line in enumerate(file):
            for x, char in enumerate(line.strip()):
                data[(x, y)] = char

        return data


def solve_dijkstra(matrix, source, goal) -> int:
    def get_neighbours(t: tuple[int, int]):
        letter = ord(matrix[t])

        x, y = t
        tuples = [(x + a, y + b) for a, b in [(1, 0), (-1, 0), (0, 1), (0, -1)]]
        tmp = []
        for t in tuples:
            entry = matrix.get(t)
            if entry:
                k = ord(entry)
                if k <= letter or k == letter + 1:
                    tmp.append(t)

        return tmp

    frontier = []
    heapq.heappush(frontier, (0, source))
    cost_so_far = {source: 1}

    while frontier:
        current = heapq.heappop(frontier)[1]

        if current == goal:
            break

        for neighbour in get_neighbours(current):
            new_cost = cost_so_far[current] + 1
            if neighbour not in cost_so_far or new_cost < cost_so_far[neighbour]:
                cost_so_far[neighbour] = new_cost
                priority = new_cost
                heapq.heappush(frontier, (priority, neighbour))
    if cost_so_far.get(goal):
        return cost_so_far[goal] - 1
    else:
        return 1_000_000


def get_possible_neighbours(t: tuple[int, int], grid):
    letter = ord(grid[t])

    x, y = t
    tuples = [(x + a, y + b) for a, b in [(1, 0), (-1, 0), (0, 1), (0, -1)]]
    tmp = []
    for t in tuples:
        entry = grid.get(t)
        if entry:
            k = ord(entry)
            if k <= letter or k == letter + 1:
                tmp.append(t)

    return tmp


def first_part(data: dict[tuple[int, int], str]) -> int:
    grid = copy.deepcopy(data)
    starting = None
    goal = None
    for k, v in grid.items():
        if v == "S":
            starting = k
        if v == "E":
            goal = k

    grid[starting] = "a"
    grid[goal] = "z"

    return solve_dijkstra(grid, starting, goal)


def second_part(data: dict[tuple[int, int], str]) -> int:
    grid = copy.deepcopy(data)
    starting = []
    goal = None
    for k, v in grid.items():
        if v == "S":
            starting.append(k)
        elif v == "a":
            starting.append(k)
        elif v == "E":
            goal = k

    grid[goal] = "z"
    result = 1_000_000
    for starting_point in starting:
        result = min(result, solve_dijkstra(grid, starting_point, goal))

    return result


if __name__ == "__main__":
    problem_input = get_problem_input("012.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {first_part(problem_input) == 449}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {second_part(problem_input) == 443}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
