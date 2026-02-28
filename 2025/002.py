import itertools
import time


def get_problem_input(filename: str) -> list[tuple[int, int]]:
    with open(filename, mode="r", encoding="utf-8") as file:
        data = []
        for line in file:
            product_ranges = line.strip().split(",")
            for product_range in product_ranges:
                if not product_range.strip():
                    continue
                numbers = product_range.split("-")
                data.append((int(numbers[0]), int(numbers[1])))
        return data


def duplicated_ids(bounds: tuple[int, int]) -> list[int]:
    def get_numbers(size: int) -> list[int]:
        if size % 2 != 0:
            return []
        left_side = size // 2
        return [int(f"{x}{x}") for x in range(10 ** (left_side - 1), 10**left_side)]

    # It's obvious that if you iterate, this is going to fail for part II
    # The range tells you how many digits and the numbers to check must be an even amount of digits
    a, z = bounds
    return []


def is_invalid(number: int) -> bool:
    n = str(number)
    return len(n) % 2 == 0 and n[: len(n) // 2] == n[len(n) // 2 :]


def is_repeating(number: str) -> bool:
    # Length can now be odd or even
    cap = (len(number) // 2) + 1
    for size in range(1, cap + 1):
        chunks = list(itertools.batched(number, size))
        if len(chunks) >= 2 and len(set(chunks)) == 1:
            return True
    return False


def first_part(product_ranges: list[tuple[int, int]]) -> int:
    invalid = 0
    for product_range in product_ranges:
        for n in range(product_range[0], product_range[1] + 1):
            if is_invalid(n):
                invalid += n
    return invalid


def second_part(product_ranges: list[tuple[int, int]]) -> int:
    print(is_repeating("2121212121"))
    invalid = 0
    for product_range in product_ranges:
        for n in range(product_range[0], product_range[1] + 1):
            if is_repeating(str(n)):
                invalid += n
    return invalid


if __name__ == "__main__":
    problem_input = get_problem_input(__file__.replace(".py", ".txt"))
    print("First Part")
    start = time.perf_counter_ns()
    solution = first_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 13108371860}")
    print("===========")
    print("Second Part")
    start = time.perf_counter_ns()
    solution = second_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 22471660255}")
    print("===========", end="")
