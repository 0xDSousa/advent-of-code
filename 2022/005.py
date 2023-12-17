import copy
import itertools
import re
import time
from collections import defaultdict


def get_problem_input(
    filename: str,
) -> tuple[dict[int, list[str]], list[tuple[int, int, int]]]:
    def batched(iterable, n):
        it = iter(iterable)
        while batch := list(itertools.islice(it, n)):
            yield batch

    with open(filename, "r", encoding="utf-8") as file:
        crates = defaultdict(lambda: [])

        lines = iter(file)

        line = next(lines)
        while line.rstrip():
            if line.startswith(" 1 "):  # We have reached the bottom row
                break
            column = 1
            for section in batched(line, 4):
                tmp = "".join(section)
                if tmp != "    ":  # Blank column
                    crates[column].append(tmp.strip())
                column += 1
            line = next(lines)
        # Consume the blank line
        next(lines)

        instructions = []
        while line:
            pattern = re.compile(r"move (\d+) from (\d+) to (\d+)")
            if groups := re.match(pattern, line):
                instructions.append(
                    (int(groups.group(1)), int(groups.group(2)), int(groups.group(3)))
                )
                pass

            line = next(lines, None)
        return dict(crates), instructions


def first_part(data: tuple[dict[int, list[str]], list[tuple[int, int, int]]]) -> str:
    crates, instructions = data
    crates = copy.deepcopy(crates)

    for instruction in instructions:
        quantity, source, destination = instruction
        for _ in range(quantity):
            crates[destination].insert(0, crates[source].pop(0))

    return "".join(
        crates[i][0].replace("[", "").replace("]", "") for i in sorted(crates.keys())
    )


def second_part(data: tuple[dict[int, list[str]], list[tuple[int, int, int]]]) -> str:
    crates, instructions = data
    crates = copy.deepcopy(crates)

    for instruction in instructions:
        quantity, source, destination = instruction
        collect = []
        for _ in range(quantity):
            collect.append(crates[source].pop(0))
        for crate in reversed(collect):
            crates[destination].insert(0, crate)

    return "".join(
        crates[i][0].replace("[", "").replace("]", "") for i in sorted(crates.keys())
    )


if __name__ == "__main__":
    problem_input = get_problem_input("005.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {first_part(problem_input) == 'HBTMTBSDC'}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {second_part(problem_input) == 2585}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
