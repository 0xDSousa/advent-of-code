import itertools
import time


def get_problem_input(filename: str) -> list[str]:
    with open(filename, mode="r", encoding="utf-8") as file:
        return [line.strip() for line in file.readlines()]


def first_part(banks: list[str]) -> int:
    joltage = 0
    for bank in banks:
        left, right = 0, 0
        for index, letter in enumerate(bank):
            score = int(letter)
            if score > left and index < len(bank) - 1:
                left = score
                right = 0
            elif score > right:
                right = score
        joltage += int(f'{left}{right}')
    return joltage

# Greedy Monotonic stack for the win - did not know about this in O(n)
def largest_number(bank:str,size:int) -> int:
    stack = []
    buffer = len(bank) - size

    for digit in bank:
        while buffer > 0 and stack and stack[-1] < digit:
            # New number is bigger than the previous one - pop until that's no longer true
            # I didn't convert to int but str comparison works because ascii_digits sets the order.
            stack.pop()
            buffer -= 1
        stack.append(digit)

    return int("".join(stack[:size]))


def second_part(banks: list[str]) -> int:
    joltage = 0
    for bank in banks:
        joltage += largest_number(bank,12)
    return joltage


if __name__ == "__main__":
    problem_input = get_problem_input(__file__.replace(".py", ".txt"))
    print("First Part")
    start = time.perf_counter_ns()
    solution = first_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 17193}")
    print("===========")
    print("Second Part")
    start = time.perf_counter_ns()
    solution = second_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 171297349921310}")
    print("===========", end="")
