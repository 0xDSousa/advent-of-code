import time


def get_problem_input(
    filename: str,
) -> dict[tuple[int, int], tuple[int, int]]:
    with open(filename, "r", encoding="utf-8") as file:
        return {index: int(line.strip()) for index, line in enumerate(file)}


def first_part(data) -> int:
    sequence = list(data.values())
    # print(sequence)
    for index in range(len(data)):
        value = data[index]
        current = sequence.index(value)
        sequence.pop(current)
        current = (current + value) % len(sequence)
        if current == 0:
            sequence.append(value)
        else:
            sequence.insert(current, value)

    # print(sequence)
    zero = sequence.index(0)
    return sum(
        (
            sequence[(zero + 1000) % len(sequence)],
            sequence[(zero + 2000) % len(sequence)],
            sequence[(zero + 3000) % len(sequence)],
        )
    )


def second_part(data: dict[tuple[int, int], tuple[int, int]]) -> int:
    pass


if __name__ == "__main__":
    problem_input = get_problem_input("020.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {first_part(problem_input) == -11553}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem_input)}")
    end = time.perf_counter_ns()
    # print(f"Correct: {second_part(problem_input) == 5293066988627}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
