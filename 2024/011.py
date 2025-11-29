import time


def get_problem_input(filename: str) -> list[str]:
    with open(filename, mode="r", encoding="utf-8") as file:
        return file.read().split()


def blink(configuration: list[str], times: int) -> int:
    for _ in range(times):
        new_configuration = []
        for stone in configuration:
            if stone == "0":
                new_configuration.append("1")
            elif len(stone) % 2 == 0:
                left, right = stone[: len(stone) // 2], stone[len(stone) // 2 :]
                left = left.lstrip("0")
                right = right.lstrip("0")
                if not left:
                    left = "0"
                if not right:
                    right = "0"
                new_configuration.append(left)
                new_configuration.append(right)
            else:
                new_configuration.append(str(int(stone) * 2024))
        configuration = new_configuration
    return len(configuration)


def expand(stone: str, times: int, count: int) -> int:
    if times == 0:
        return count

    # Zero stone adds none to the count
    if stone == "0":
        return expand("1", times - 1, count)

    # Even length stone adds one to the count because it splits
    if len(stone) % 2 == 0:
        left, right = stone[: len(stone) // 2], stone[len(stone) // 2 :]
        left = left.lstrip("0")
        right = right.lstrip("0")
        if not left:
            left = "0"
        if not right:
            right = "0"
        return 1 + expand(left, times - 1, count) + expand(right, times - 1, count)

    return expand(str(int(stone) * 2024), times - 1, count)


def first_part(stones: list[str]) -> int:
    return blink(stones, 25)


def second_part(stones: list[str]) -> int:
    # No matter how the stones change, their order is preserved, and they stay on their perfectly straight line.
    # We can pre-computer how many stones are generated from a given number
    result = 0
    for stone in stones:
        result += 1 + expand(stone, 25, 0)

    return result


if __name__ == "__main__":
    problem_input = get_problem_input(__file__.replace(".py", ".txt"))
    print("First Part")
    start = time.perf_counter_ns()
    solution = first_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 212655}")
    print("===========")
    print("Second Part")
    start = time.perf_counter_ns()
    solution = second_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 328790210468594}")
    print("===========", end="")
