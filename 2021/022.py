import itertools
import time
from typing import Iterable


def get_problem_input(filename: str) -> list[tuple[str, str | str, str, str]]:
    with open(filename, "r", encoding="utf-8") as file:
        data = [tuple(line.strip().split()) for line in file.readlines()]

    return data


def alu_processor(
    instructions: list[tuple[str, str | str, str, str]], digits: Iterable[int]
):
    registers = {"w": 0, "x": 0, "y": 0, "z": 0}

    def process_instruction(command: tuple[str, str | str, str, str]):
        if len(command) == 2:  # It's inp
            cmd, store = command
            registers[store] = next(digits)
        else:
            cmd, store, operator = command
            if operator.startswith("-") or operator.isdigit():  # Literal number
                operator = int(operator)
            else:
                operator = registers[operator]

            if cmd == "add":
                registers[store] += operator
            elif cmd == "mul":
                registers[store] *= operator
            elif cmd == "div":
                registers[store] //= operator
            elif cmd == "mod":
                registers[store] %= operator
            elif cmd == "eql":
                registers[store] = 1 if registers[store] == operator else 0
            else:
                raise Exception("Command not recognized")

    for instruction in instructions:
        process_instruction(instruction)

    return registers


def first_part(instructions: list[tuple[str, str, str]]):
    for serial in itertools.product([1, 2, 3, 4, 5, 6, 7, 8, 9], repeat=14):
        outputs = alu_processor(instructions, iter(serial))
        if outputs["z"] == 0:
            print("WE HAVE A WINNER", serial)
            break


def second_part(problem_input):
    pass


if __name__ == "__main__":
    problem_input = get_problem_input("022.txt")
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
