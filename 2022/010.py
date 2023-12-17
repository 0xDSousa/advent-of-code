import collections
import time


def get_problem_input(
    filename: str,
) -> list[tuple[str, int]]:
    with open(filename, "r", encoding="utf-8") as file:
        data = []
        for line in file:
            if line.startswith("noop"):
                data.append((line.strip(), None))
            else:
                instruction, value = line.strip().split(" ")
                data.append((instruction, int(value)))

        return data


def first_part(data: list[tuple[str, int]]) -> int:
    stack = collections.deque()
    instructions = collections.deque(data)
    x = 1
    cycle = 0
    result = 0
    while cycle < 220:
        cycle += 1
        if cycle in {20, 60, 100, 140, 180, 220}:
            result += x * cycle

        # Operation is finishing
        if stack:
            x += stack.popleft()
        elif instructions:  # Queue up the next one
            instruction, value = instructions.popleft()
            if instruction == "addx":
                stack.append(value)
        else:
            break

    return result


def second_part(data: list[tuple[str, int]]) -> str:
    stack = collections.deque()
    instructions = collections.deque(data)
    x = 1
    cycle = 0
    crt_index = 0
    screen_size = 40 * 6
    screen_content = "\n"

    while cycle < screen_size:
        cycle += 1
        if crt_index in {x - 1, x, x + 1}:
            screen_content += "█"
        else:
            screen_content += "░"

        if crt_index == 39:  # Last column, back to the start
            crt_index = 0
            screen_content += "\n"
        else:
            crt_index += 1

        if stack:
            x += stack.popleft()
        elif instructions:  # Queue up the next one
            instruction, value = instructions.popleft()
            if instruction == "addx":
                stack.append(value)
        else:
            break

    return screen_content[:-1]


if __name__ == "__main__":
    problem_input = get_problem_input("010.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {first_part(problem_input) == 13060}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {second_part(problem_input) and True}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
