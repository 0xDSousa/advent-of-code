import functools
import time
from collections import defaultdict


def get_problem_input(filename: str) -> tuple[dict[int, set[int]], list[list[int]]]:
    with open(filename, mode="r", encoding="utf-8") as file:
        data = [line.strip() for line in file if line.strip()]
        rules = defaultdict(set)
        print_order = []
        for entry in data:
            if "|" in entry:
                before, after = entry.split("|")
                rules[int(before)].add(int(after))
            else:
                print_order.append(list(map(int, entry.split(","))))

        return dict(rules), print_order


def first_part(data: tuple[dict[int, set[int]], list[list[int]]]) -> int:
    result = 0
    rules, print_order = data

    for order in print_order:
        seen = set()
        for page in order:
            rule = rules.get(page, set())
            if seen.intersection(rule):
                break
            seen.add(page)
        else:
            result += order[len(order) // 2]

    return result


def sort_by_rules(rules: dict[int, set[int]], order: list[int]) -> list[int]:
    def order_by_rules(a: int, b: int) -> int:
        if b in rules.get(a, set()):
            return 1
        if a in rules.get(b, set()):
            return -1

        return 0

    return sorted(order, key=functools.cmp_to_key(order_by_rules))


def second_part(data: tuple[dict[int, set[int]], list[list[int]]]) -> int:
    result = 0
    rules, print_order = data

    for order in print_order:
        seen = set()
        for page in order:
            rule = rules.get(page, set())
            if seen.intersection(rule):
                new_order = sort_by_rules(rules, order)
                result += new_order[len(new_order) // 2]
                break
            seen.add(page)

    return result


if __name__ == "__main__":
    problem_input = get_problem_input(__file__.replace(".py", ".txt"))
    print("First Part")
    start = time.perf_counter_ns()
    solution = first_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 6051}")
    print("===========")
    print("Second Part")
    start = time.perf_counter_ns()
    solution = second_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 5093}")
    print("===========", end="")
