import time


def get_problem_input(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return [list(line.strip()) for line in file]


def simulate_galaxy_expansion(galaxy_map: list[list[str]], factor=1) -> list[list[str]]:
    expanded_galaxy = [[] for _ in range(len(galaxy_map))]
    # Vertical expansion
    for index, value in enumerate(galaxy_map[0]):
        column = {row[index] for row in galaxy_map}
        if "#" not in column:
            for i in range(len(galaxy_map)):
                for _ in range(factor):
                    expanded_galaxy[i].append(".")
        for i in range(len(galaxy_map)):
            expanded_galaxy[i].append(galaxy_map[i][index])

    final_galaxy = []
    # Horizontal expansion
    for row in expanded_galaxy:
        if "#" not in row:
            for _ in range(factor):
                final_galaxy.append(row)
        final_galaxy.append(row)

    return final_galaxy


def calculate_galaxy_expansion(
    galaxy_map: list[list[str]], factor=1
) -> list[tuple[int, int]]:
    # Gather all galaxies
    galaxies = {}
    for y, row in enumerate(galaxy_map):
        for x, value in enumerate(row):
            if value == "#":
                galaxies[(x, y)] = []

    # Compute horizontal expansion
    for index, value in enumerate(galaxy_map[0]):
        column = {row[index] for row in galaxy_map}
        if "#" not in column:
            # Find all galaxies to the right of this point and put it on the stack
            for x, y in galaxies:
                if x > index:
                    galaxies[(x, y)].append((factor, 0))

    # Computer vertical expansion - everything bellow grows
    for index, row in enumerate(galaxy_map):
        if "#" not in row:
            for x, y in galaxies:
                if y > index:
                    galaxies[(x, y)].append((0, factor))

    # Now we compute all increases
    final_galaxies = []
    for location, increases in galaxies.items():
        x, y = location
        for h, v in increases:
            x += h
            y += v
        final_galaxies.append((x, y))

    return final_galaxies


def manhattan_distance(point_a, point_b) -> int:
    return abs(point_a[0] - point_b[0]) + abs(point_a[1] - point_b[1])


def first_part(data) -> int:
    galaxy_map = simulate_galaxy_expansion(data)
    galaxies = []
    for y, row in enumerate(galaxy_map):
        for x, value in enumerate(row):
            if value == "#":
                galaxies.append((x, y))

    value = 0
    # Compute all distances
    for galaxy in galaxies:
        for destination in galaxies:
            value += manhattan_distance(galaxy, destination)

    return value // 2


def second_part(data) -> int:
    galaxies = calculate_galaxy_expansion(data, factor=999_999)

    value = 0
    # Compute all distances
    for galaxy in galaxies:
        for destination in galaxies:
            value += manhattan_distance(galaxy, destination)

    return value // 2


if __name__ == "__main__":
    problem_input = get_problem_input("011.txt")
    print("First Part")
    start = time.perf_counter_ns()
    solution = first_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 1842168671}")
    print("===========")
    print("Second Part")
    start = time.perf_counter_ns()
    solution = second_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 903}")
