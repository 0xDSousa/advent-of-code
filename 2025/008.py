import functools
import math
import operator
import time
from collections import defaultdict


def get_problem_input(filename: str) -> list[tuple[int, ...]]:
    with open(filename, mode="r", encoding="utf-8") as file:
        return [tuple(map(int, (line.strip().split(",")))) for line in file]


def distance_3d(p1, p2):
    """
    Calculates the Euclidean distance between two 3D points.

    Args:
        p1 (tuple): A tuple containing the (x1, y1, z1) coordinates.
        p2 (tuple): A tuple containing the (x2, y2, z2) coordinates.

    Returns:
        float: The straight-line distance between p1 and p2.
    """
    x1, y1, z1 = p1
    x2, y2, z2 = p2

    distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2)
    return distance


def first_part(boxes: list[tuple[int, ...]]) -> int:
    # First we need to compute the distance from every point to every other point
    distances = defaultdict(lambda: defaultdict(float))
    shortest_distances = []
    for index, p in enumerate(boxes):
        for q in boxes[index + 1 :]:
            distance = distance_3d(p, q)
            distances[p][q] = distances[q][p] = distance
            shortest_distances.append((p, q, distance))

    # Sort them by distance and go from there
    list.sort(shortest_distances, key=operator.itemgetter(2))

    connected = []
    connections = 0

    for p, q, distance in shortest_distances[:1000]:
        connections += 1
        p_search = [c for c in connected if p in c]
        q_search = [c for c in connected if q in c]
        if p_search == q_search:
            if not p_search:  # They are both empty
                connected.append({p, q})
            else:  # Both in the same circuit already
                pass
        else:
            if not p_search and q_search:
                if len(q_search) != 1:
                    raise AssertionError
                q_search[0].add(p)
            elif not q_search and p_search:
                if len(p_search) != 1:
                    raise AssertionError
                p_search[0].add(q)
            else:
                # We need to merge circuits
                if len(p_search) != 1 and len(q_search) != 1:
                    raise AssertionError
                p_search[0].update(q_search[0])
                q_search[0].clear()

                connected = [c for c in connected if c]

    list.sort(connected, key=len, reverse=True)
    return functools.reduce(operator.mul, map(len, connected[:3]))


def second_part(boxes: list[tuple[int, ...]]) -> int:
    # First we need to compute the distance from every point to every other point
    distances = defaultdict(lambda: defaultdict(float))
    shortest_distances = []
    for index, p in enumerate(boxes):
        for q in boxes[index + 1 :]:
            distance = distance_3d(p, q)
            distances[p][q] = distances[q][p] = distance
            shortest_distances.append((p, q, distance))

    # Sort them by distance and go from there
    list.sort(shortest_distances, key=operator.itemgetter(2))

    connected = [{box} for box in boxes]

    for p, q, distance in shortest_distances:
        p_search = [c for c in connected if p in c]
        q_search = [c for c in connected if q in c]
        if p_search == q_search:
            if not p_search:  # They are both empty
                connected.append({p, q})
            else:  # Both in the same circuit already
                pass
        else:
            if not p_search and q_search:
                if len(q_search) != 1:
                    raise AssertionError
                q_search[0].add(p)
            elif not q_search and p_search:
                if len(p_search) != 1:
                    raise AssertionError
                p_search[0].add(q)
            else:
                # We need to merge circuits
                if len(p_search) != 1 and len(q_search) != 1:
                    raise AssertionError
                p_search[0].update(q_search[0])
                q_search[0].clear()

                connected = [c for c in connected if c]
                if len(connected) == 1:
                    return p[0] * q[0]

    return -1


if __name__ == "__main__":
    problem_input = get_problem_input(__file__.replace(".py", ".txt"))
    print("First Part")
    start = time.perf_counter_ns()
    solution = first_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 96672}")
    print("===========")
    print("Second Part")
    start = time.perf_counter_ns()
    solution = second_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 22517595}")
    print("===========", end="")
