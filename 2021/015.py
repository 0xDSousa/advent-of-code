import heapq
import time


def get_problem_input(filename: str) -> dict[tuple[int, int], int]:
    with open(filename, "r", encoding="utf-8") as file:
        data = {}
        for y, row in enumerate(file):
            for x, value in enumerate(map(int, row.strip())):
                data[(x, y)] = value

    return data


def solve_dijkstra(matrix, source, goal) -> int:
    def get_neighbours(t: tuple[int, int]):
        # Only returns valid neighbours
        x, y = t
        return [
            n for n in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)) if n in matrix
        ]

    frontier = []
    heapq.heappush(frontier, (0, source))
    risk_so_far = {source: 0}

    while frontier:
        current = heapq.heappop(frontier)[1]

        if current == goal:
            break

        for neighbour in get_neighbours(current):
            new_risk = risk_so_far[current] + matrix[neighbour]
            if neighbour not in risk_so_far or new_risk < risk_so_far[neighbour]:
                risk_so_far[neighbour] = new_risk
                priority = new_risk
                heapq.heappush(frontier, (priority, neighbour))

    return risk_so_far[goal]


def first_part(data: dict[tuple[int, int], int]) -> int:
    return solve_dijkstra(data, min(data), max(data))


# For the second part, we have to enlarge the matrix 5x
# Since the score for a cell is the max score from a cell that is left or above
def second_part(data: dict[tuple[int, int], int]) -> int:
    # Let's take the original data and enlarge it 5x
    max_x, max_y = max(data)
    width = max_x + 1
    height = max_y + 1
    max_x = width * 5
    max_y = height * 5

    matrix = {(x, y): None for x in range(max_x) for y in range(max_y)}

    # We fill in the original matrix as a seed
    for k, v in data.items():
        matrix[k] = v

    # We now populate the matrix using the data
    for p in range(max_x):
        for q in range(max_y):
            # We look to the left and up and choose the max of that value + 1
            left = matrix[(p - width, q)] if (p - width) >= 0 else -1
            up = matrix[(p, q - height)] if (q - height) >= 0 else -1
            risk = max(left, up) + 1
            if risk == 0:
                risk = matrix[(p, q)]
            elif risk > 9:
                risk = 1
            matrix[(p, q)] = risk

    return solve_dijkstra(matrix, min(matrix), max(matrix))


if __name__ == "__main__":
    problem_input = get_problem_input("015.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem_input)}")
    end = time.perf_counter_ns()
    # Solving the problem modifies the input
    print(f"Correct: {first_part(problem_input) == 583}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {second_part(problem_input) == 2927}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
