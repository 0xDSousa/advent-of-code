import copy
import time


def get_problem_input(
    filename: str,
) -> list[tuple[list, list]]:
    with open(filename, "r", encoding="utf-8") as file:
        data = {}
        for line in file:
            directions = line.strip().split(" -> ")
            x, y = eval(directions[0])
            data[(x, y)] = "#"
            for entry in directions[1:]:
                a, b = eval(entry)
                if x == a:  # Vertical line
                    head, tail = min(y, b), max(y, b)
                    while head <= tail:
                        data[(x, head)] = "#"
                        head += 1
                else:
                    head, tail = min(x, a), max(x, a)
                    while head <= tail:
                        data[(head, y)] = "#"
                        head += 1

                x, y = a, b

        return data


def can_move(x, y, cave):
    return (x, y) not in cave


def at_rest(x, y, cave):
    return cave.get((x, y)) == "o"


def simulate_falling(x, y, cave, cave_floor=-1) -> tuple[int, int]:
    if y == cave_floor:
        return x, y
    if can_move(x, y + 1, cave):
        y += 1
    elif can_move(x - 1, y + 1, cave):
        x -= 1
        y += 1
    elif can_move(x + 1, y + 1, cave):
        x += 1
        y += 1

    return x, y


def first_part(data) -> int:
    cave = copy.deepcopy(data)
    # Any Y value that hits the void line is falling forever
    void_line = max(cave.keys(), key=lambda t: t[1])[1]

    units = 0
    while units < 1_000_000:
        units += 1  # We drop one unit of sand
        x, y = 500, 0
        while not at_rest(x, y, cave):
            if y >= void_line:
                return units - 1
            a, b = simulate_falling(x, y, cave)
            if a == x and b == y:  # We are stuck
                cave[(x, y)] = "o"
            else:
                x, y = a, b

    return -1


def second_part(data) -> int:
    cave = copy.deepcopy(data)
    # Any Y value that hits the floor stays on top of it
    floor = 2 + max(cave.keys(), key=lambda t: t[1])[1]
    floor_line = floor - 1

    units = 0
    while units < 1_000_000:
        units += 1
        x, y = 500, 0
        while not at_rest(x, y, cave):
            a, b = simulate_falling(x, y, cave, floor_line)
            if a == x and b == y:  # We are stuck
                cave[(x, y)] = "o"
            else:
                x, y = a, b
            # We have clogged the spout
            if x == 500 and y == 0:
                return units

    return -1


if __name__ == "__main__":
    problem_input = get_problem_input("014.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {first_part(problem_input) == 892}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {second_part(problem_input) == 27155}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
