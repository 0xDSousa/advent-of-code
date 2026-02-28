import time


def get_problem_input(filename: str) -> tuple[list[tuple[int, int]], list[int]]:
    with open(filename, mode="r", encoding="utf-8") as file:
        ranges = []
        ingredients = []
        for line in file:
            if "-" in line:
                a, b = line.strip().split("-")
                ranges.append((int(a), int(b)))
            elif line.strip():
                ingredients.append(int(line.strip()))

        return ranges, ingredients


def first_part(recipes: tuple[list[tuple[int, int]], list[int]]) -> int:
    ranges, ingredients = recipes
    fresh = 0
    for ingredient in ingredients:
        for r in ranges:
            a, z = r
            if a <= ingredient <= z:
                fresh += 1
                break

    return fresh


def merge_ranges(ranges: list[tuple[int, int]]) -> list[tuple[int, int]]:
    ranges = sorted(ranges, key=lambda x: x[0])
    merged_ranges = [ranges[0]]
    for r in ranges[1:]:
        x1, x2 = merged_ranges[-1]
        y1, y2 = r
        if max(x1, y1) <= min(x2, y2):
            merged_ranges[-1] = (x1, max(x2, y2))
        else:
            merged_ranges.append(r)

    return merged_ranges


def second_part(recipes: tuple[list[tuple[int, int]], list[int]]) -> int:
    ranges, ingredients = recipes
    fresh = 0

    ranges = merge_ranges(ranges)
    for r in ranges:
        a, z = r
        fresh += z - a + 1

    return fresh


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
