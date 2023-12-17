import time


def get_problem_input(filename: str):
    with open(filename, "r", encoding="utf-8") as file:
        positions = list(map(int, file.readline().strip().split(",")))

    return positions


def get_minimum_cost(positions, distance_function: callable) -> int:
    # Shortest path solution
    inf = 10**9 + 7

    # We first calculate the distance between the starting positions and every other position
    top = max(positions)
    distances = {k: {v: inf for v in range(top + 1)} for k in range(top + 1)}

    # Populate the distances
    for origin in distances:
        for destination in distances[origin]:
            distances[origin][destination] = distance_function(origin, destination)

    # Now for every starting position and every destination position, we get the minimum total cost
    result = inf
    for destination_position in range(top + 1):
        cost = 0
        for position in positions:
            cost += distances[position][destination_position]
            if cost > result:  # Early stoppage, no need to continue
                break
        result = min(cost, result)

    return result


def first_part(positions):
    def distance_function(x, y):
        return abs(x - y)

    return get_minimum_cost(positions, distance_function)


def second_part(positions):
    def distance_function(x, y):
        n = abs(x - y)
        return (n * (n + 1)) // 2

    return get_minimum_cost(positions, distance_function)


if __name__ == "__main__":
    problem_input = get_problem_input("007.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem_input)}")
    end = time.perf_counter_ns()
    # Solving the problem modifies the input
    print(f"Correct: {first_part(problem_input) == 352707}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {second_part(problem_input) == 95519693}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
