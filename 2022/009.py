import math
import time


def get_problem_input(
    filename: str,
) -> list[tuple[str, int]]:
    with open(filename, "r", encoding="utf-8") as file:
        data = []
        for line in file:
            direction, motion = line.strip().split(" ")
            data.append((direction, int(motion)))

        return data


def get_distance(x1: int, y1: int, x2: int, y2: int) -> int:
    return int(math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2))


def make_move(x: int, y: int, direction: str) -> tuple[int, int]:
    match direction:
        case "R":
            return x + 1, y
        case "L":
            return x - 1, y
        case "U":
            return x, y + 1
        case "D":
            return x, y - 1


def get_closer(head_x: int, head_y: int, tail_x: int, tail_y: int) -> tuple[int, int]:
    x_move = 1 if head_x > tail_x else -1
    y_move = 1 if head_y > tail_y else -1

    return tail_x + x_move, tail_y + y_move


def first_part(data: list[tuple[str, int]]) -> int:
    head_x, head_y = 0, 0
    tail_x, tail_y = 0, 0
    visited = {(tail_x, tail_y)}
    for direction, steps in data:
        for _ in range(steps):
            head_x, head_y = make_move(head_x, head_y, direction)
            # Tail only moves if the distance is larger than 1
            if get_distance(head_x, head_y, tail_x, tail_y) > 1:
                # If tail in the same row or column, we move in the same direction
                if head_x == tail_x or head_y == tail_y:
                    tail_x, tail_y = make_move(tail_x, tail_y, direction)
                else:  # If not, we move diagonally
                    tail_x, tail_y = get_closer(head_x, head_y, tail_x, tail_y)
                visited.add((tail_x, tail_y))

    return len(visited)


def representation(knots):
    positions = set(knots.values())
    for y in range(10, 0, -1):
        print(y, " ", end="")
        for x in range(-5, 20):
            if (x, y) in positions:
                p = ""
                for k, v in knots.items():
                    if v == (x, y):
                        print(k, end=" ")
                        break
            else:
                print(". ", end="")
        print()


def determine_direction(head_x, head_y, tail_x, tail_y):
    if head_x < tail_x:
        return "L"
    if head_x > tail_x:
        return "R"
    if head_y < tail_y:
        return "D"
    if head_y > tail_y:
        return "U"


def second_part(data: list[tuple[str, int]]) -> int:
    # Head is now knot 0
    knots = {n: (0, 0) for n in range(10)}
    visited = {knots[9]}
    # representation(knots)
    # print("=======")
    for direction, steps in data:
        for _ in range(steps):
            head_x, head_y = knots[0]
            head_x, head_y = make_move(head_x, head_y, direction)
            knots[0] = (head_x, head_y)

            for n in range(1, 10):
                tail_x, tail_y = knots[n]
                if get_distance(head_x, head_y, tail_x, tail_y) > 1:
                    # If tail in the same row or column, we move in the same direction
                    if head_x == tail_x or head_y == tail_y:
                        follow = determine_direction(head_x, head_y, tail_x, tail_y)
                        tail_x, tail_y = make_move(tail_x, tail_y, follow)
                    else:  # If not, we move diagonally
                        tail_x, tail_y = get_closer(head_x, head_y, tail_x, tail_y)

                knots[n] = (tail_x, tail_y)

                if n == 9:
                    visited.add(knots[n])

                head_x, head_y = tail_x, tail_y
            # Debug
            # representation(knots)
            # print("=======")

    # print(visited)
    return len(visited)


if __name__ == "__main__":
    problem_input = get_problem_input("009.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {first_part(problem_input) == 1681}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {second_part(problem_input) == 1}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
