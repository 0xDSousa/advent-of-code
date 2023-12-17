import time


def get_problem_input(filename: str) -> list[tuple[str, int]]:
    with open(filename, "r", encoding="utf-8") as file:
        data = []
        for line in file:
            direction, value = line.strip().split(" ")
            data.append((direction, int(value)))

    return data


def first_part(data: list[tuple[str, int]]) -> int:
    location = {"x": 0, "y": 0}

    for direction, value in data:
        if direction == "forward":
            location["x"] += value
        elif direction == "up":
            location["y"] -= value
        else:
            location["y"] += value

    return location["x"] * location["y"]


def second_part(data: list[tuple[str, int]]) -> int:
    location = {"x": 0, "y": 0, "aim": 0}

    for direction, value in data:
        if direction == "forward":
            location["x"] += value
            location["y"] += location["aim"] * value
        elif direction == "up":
            location["aim"] -= value
        else:
            location["aim"] += value

    return location["x"] * location["y"]


if __name__ == "__main__":
    problem_input = get_problem_input("002.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {first_part(problem_input) == 1813801}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {second_part(problem_input) == 1960569556}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
