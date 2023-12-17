import copy
import time
from collections import defaultdict

from sympy import Line, Point2D, Polygon


def get_problem_input(
    filename: str,
) -> dict[tuple[int, int], tuple[int, int]]:
    with open(filename, "r", encoding="utf-8") as file:
        data = {}
        for line in file:
            line = (
                line.strip()
                .replace("Sensor at x=", "")
                .replace(": closest beacon is at x=", ",")
                .replace(", y=", ",")
            )
            x, y, a, b = map(int, line.split(","))
            data[(x, y)] = (a, b)

        return data


def get_manhattan_distance(first, second):
    return sum(abs(e1 - e2) for e1, e2 in zip(first, second))


def first_part(data: dict[tuple[int, int], tuple[int, int]]) -> int:
    sensors = copy.deepcopy(data)
    goal = 2000000
    distances = {
        sensor: get_manhattan_distance(sensor, beacon)
        for sensor, beacon in sensors.items()
    }

    tmp = {}
    # Now we check which beacons, when fully extended, can even reach the line
    for sensor, distance in distances.items():
        x, y = sensor
        if abs(y - goal) <= distance:  # A fully vertical line will touch the goal line
            tmp[sensor] = distance

    distance = tmp

    # Now we only have points that touch the line, we calculate the projection onto the line
    # The Manhattan distance goes 1 -> 3 -> 5, so we can calculate how many points will be on the line
    # from how far the apex is above or below it as it will be 2n+1
    intervals = []
    for sensor, distance in distance.items():
        x, y = sensor
        projection = distance - abs(y - goal)
        # Projection will always be an odd number with our sensor x at the center
        if projection == 1:  # Single point
            intervals.append([x, x])
        else:
            intervals.append((x - projection, x + projection))

    final = set()
    for interval in intervals:
        a, b = interval
        final.update(range(a, b + 1))

    result = len(final)

    # Now we check if we have any beacons on the line and remove those
    for beacon in set(sensors.values()):
        if beacon[1] == goal:
            result -= 1

    return result


def second_part(data: dict[tuple[int, int], tuple[int, int]]) -> int:
    sensors = copy.deepcopy(data)
    distances = {
        sensor: get_manhattan_distance(sensor, beacon)
        for sensor, beacon in sensors.items()
    }

    lines = []
    polygons = []
    for sensor, distance in distances.items():
        x, y = sensor
        distance += 1
        # So we can determine the equations that define the outer perimeter of the bounding box
        p1, p2, p3, p4 = [
            (x - distance, y),
            (x + distance, y),
            (x, y + distance),
            (x, y - distance),
        ]
        l1, l2, l3, l4 = Line(p1, p2), Line(p2, p3), Line(p3, p4), Line(p4, p1)
        lines.extend([l1, l2, l3, l4])
        distance -= 1
        p1, p2, p3, p4 = [
            (x - distance, y),
            (x + distance, y),
            (x, y + distance),
            (x, y - distance),
        ]

        pp = Polygon(p1, p2, p3, p4)
        polygons.append(pp)

    intersections = defaultdict(int)
    for index, first in enumerate(lines):
        for second in lines[index:]:
            p = first.intersection(second)
            if p:
                p = p.pop()
                if type(p) == Point2D and (
                    not any(pp.encloses_point(p) for pp in polygons)
                ):
                    intersections[p] += 1

    result = 0
    pointer = None
    for k, v in sorted(intersections.items(), key=lambda t: t[0][1]):
        x, y = k
        print(x, y)
        if v > result:
            result = v
            pointer = k

    return (pointer[0] * 4000000) + pointer[1]


if __name__ == "__main__":
    problem_input = get_problem_input("015.txt")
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
