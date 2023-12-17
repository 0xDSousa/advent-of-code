import re
import time


def get_problem_input(filename: str) -> dict[int, [tuple[int, int, int]]]:
    with open(filename, "r", encoding="utf-8") as file:
        data = {}
        scanner_id = -1
        for line in file:
            line = line.strip()
            if not line:  # Spacer line
                continue
            if m := re.match("--- scanner (\\d+) ---", line.strip()):
                scanner_id = int(m.group(1))
                data[scanner_id] = []
            elif m := re.match("(-?\\d+),(-?\\d+),(-?\\d+)", line):
                data[scanner_id].append(
                    (int(m.group(1)), int(m.group(2)), int(m.group(3)))
                )

    return data


def transformations(point: tuple) -> list[tuple[int, int, int]]:
    x, y, z = point
    # We now return every possible transformation concerning the scanner's orientation
    # There are 24 possible orientations 2x2x2x4, the last one being "what is up" for them
    return [
        (x, y, z),
        (x, -y, -z),
        (x, z, -y),
        (x, -z, y),
        (-x, y, -z),
        (-x, -y, z),
        (-x, z, y),
        (-x, -z, -y),
        (y, x, -z),
        (y, -x, z),
        (y, z, x),
        (y, -z, -x),
        (-y, x, z),
        (-y, -x, -z),
        (-y, z, -x),
        (-y, -z, x),
        (z, x, y),
        (z, -x, -y),
        (z, y, -x),
        (z, -y, x),
        (-z, x, -y),
        (-z, -x, y),
        (-z, y, x),
        (-z, -y, -x),
    ]


def get_distance(first: tuple[int, int, int], second: tuple[int, int, int]) -> int:
    # Using Manhattan distance is key here.
    # Euclidian distance, with all the floating math will lead you astray
    # Manhattan distance doesn't care about orientation
    x_1, y_1, z_1 = first
    x_2, y_2, z_2 = second

    return (x_1 - x_2) + (y_1 - y_2) + (z_1 - z_2)


def first_part(scanners: dict[int, [tuple[int, int, int]]]) -> int:
    compare = []

    for scanner, points in scanners.items():
        distances = []
        for a in points:
            for b in points:
                if a == b:
                    continue
                distance = get_distance(a, b)
                distances.append(distance)

        compare.append(distances)

    # Now we compare them for common elements
    for alfa in compare:
        for beta in compare:
            value = sum(1 if a in beta else 0 for a in alfa)
            print("Common values:", value)

    # We need to find 12 overlapping beacons - not all scanners overlap


def second_part(scanners):
    pass


if __name__ == "__main__":
    problem_input = get_problem_input("019.txt")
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
