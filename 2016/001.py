import time


def get_problem_input(filename):
    with open(filename, "r", encoding="utf-8") as file:
        instructions = file.readline().strip().split(", ")

    return instructions


def parse_instruction(
    instruction: str, x: int, y: int, direction: int
) -> tuple[int, int]:
    directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    rotation = instruction[0]
    distance = int(instruction[1:])
    if rotation == "L":
        direction = (direction - 1) % 4
    elif rotation == "R":
        direction = (direction + 1) % 4
    else:
        raise Exception("Failed to parse instruction!")

    delta_x, delta_y = directions[direction]
    x += distance * delta_x
    y += distance * delta_y

    return x, y, direction


def first_part(instructions: list[str]) -> int:
    # 1 means UP - North
    x, y, direction = 0, 0, 1
    for instruction in instructions:
        x, y, direction = parse_instruction(instruction, x, y, direction)

    return abs(x) + abs(y)


# For the second part we need to keep track of visited individual coordinates
def second_part(instructions: list[str]) -> int:
    visited = set()
    x, y, direction = 0, 0, 1
    for instruction in instructions:
        visited.add((x, y))
        x, y, direction = parse_instruction(instruction, x, y, direction)
        print(x, y)
        if (x, y) in visited:
            return abs(x) + abs(y)

    return -1


if __name__ == "__main__":
    problem_input = get_problem_input("001.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {first_part(problem_input) == 242}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {second_part(problem_input) == 1150}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
