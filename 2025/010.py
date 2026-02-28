import time
from collections import deque


def get_problem_input(
    filename: str,
) -> list[tuple[list[str], list[tuple[int]], list[int]]]:
    with open(filename, mode="r", encoding="utf-8") as file:
        data = []
        for line in file:
            # Three groupings
            machine = list(
                map(lambda x: True if x == "#" else False, line[1 : line.index("]")])
            )
            wiring = list(
                map(eval, line[line.index("]") + 1 : line.index("{")].split())
            )
            joltage = list(
                map(int, line[line.index("{") + 1 : line.index("}")].split(","))
            )
            data.append((machine, wiring, joltage))

    return data


def first_part(components: list[tuple[list[str], list[tuple[int]], list[int]]]) -> int:
    # Applies the button and makes a copy of the status
    def apply_button(s: list[bool], b: int | tuple[int]) -> list[bool]:
        tmp = list(s)
        for index in b:
            tmp[index] = not s[index]
        return tmp

    button_presses = 0

    for component in components:
        machine, wiring, _ = component
        depth = 0

        tmp = []
        for wire in wiring:
            if isinstance(wire, int):
                tmp.append((wire,))
            else:
                tmp.append(wire)
        wiring = tmp

        status = [False] * len(machine)
        # Press every button once and capture the status in a queue, keep iterating
        queue = deque([status])
        while queue:
            depth += 1
            status = queue.popleft()
            for wire in wiring:
                new_status = apply_button(status, wire)
                queue.append(new_status)

            if machine in queue:
                button_presses += depth
                break

    return button_presses


def second_part(graph: dict[str, list[str]]) -> int:
    pass


if __name__ == "__main__":
    problem_input = get_problem_input(__file__.replace(".py", ".txt"))
    print("First Part")
    start = time.perf_counter_ns()
    solution = first_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 5316572080628}")
    print("===========")
    print("Second Part")
    start = time.perf_counter_ns()
    solution = second_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 11299263623062}")
    print("===========", end="")
