import time


class Pipe:
    def __init__(self, symbol):
        self.symbol = symbol


def get_problem_input(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return [list(line.strip()) for line in file]


def get_starting_point(data):
    for y, row in enumerate(data):
        for x, pipe in enumerate(row):
            if pipe == "S":
                return x, y


def is_valid(data, x, y):
    return 0 <= x < len(data[0]) and 0 <= y < len(data)


def traverse(symbol, direction):
    match symbol:
        case "|":
            if direction == "N":
                return "S"
            elif direction == "S":
                return "N"
            else:
                raise Exception("Invalid direction")
        case "-":
            if direction == "E":
                return "W"
            elif direction == "W":
                return "E"
            else:
                raise Exception("Invalid direction")
        case "F":
            if direction == "S":
                return "E"
            elif direction == "E":
                return "S"
            else:
                raise Exception("Invalid direction")

        case "J":
            if direction == "N":
                return "W"
            elif direction == "W":
                return "N"
            else:
                raise Exception("Invalid direction")
        case "L":
            if direction == "E":
                return "N"
            elif direction == "N":
                return "E"
            else:
                raise Exception("Invalid direction")
        case "7":
            if direction == "S":
                return "W"
            elif direction == "W":
                return "S"
            else:
                raise Exception("Invalid direction")
        case _:
            raise Exception("No pipe")


def find_loop(location, loop, direction, data):
    x, y = location
    pipe = data[y][x]
    if pipe == "S":  # We looped
        return loop
    try:
        new_direction = traverse(pipe, direction)
        loop.append(new_direction)
        match new_direction:
            case "N":
                return find_loop((x, y + 1), loop, new_direction, data)
            case "S":
                return find_loop((x, y - 1), loop, new_direction, data)
            case "E":
                return find_loop((x + 1, y), loop, new_direction, data)
            case "E":
                return find_loop((x - 1, y), loop, new_direction, data)
    except Exception as e:
        print(e)


def first_part(data) -> int:
    # The starting point is connected to exactly two pipes
    x, y = get_starting_point(data)
    result = find_loop((x, y + 1), [], "S", data)

    return len(result)


def second_part(data) -> int:
    pass


if __name__ == "__main__":
    problem_input = get_problem_input("010.txt")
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
