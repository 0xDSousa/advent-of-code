import time


def get_problem_input(filename):
    with open(filename, "r", encoding="utf-8") as file:
        times = list(map(int, file.readline().replace("Time:", "").split()))
        record = list(map(int, file.readline().replace("Distance:", "").split()))
        return list(zip(times, record))


def hold(hold_time: int, total_time: int) -> int:
    # Speed per second is equal to hold time
    return (total_time - hold_time) * hold_time


def first_part(data) -> int:
    # Holding the button for the full time or 0 seconds does nothing
    value = 1
    for times, record in data:
        ways = 0
        for n in range(1, times):
            if hold(n, times) > record:
                ways += 1
        value *= ways
    return value


def second_part(data) -> int:
    # Fix the bad kerning
    actual_time = ""
    actual_record = ""
    for times, record in data:
        actual_time += f"{times}"
        actual_record += f"{record}"

    actual_time = int(actual_time)
    actual_record = int(actual_record)

    ways = 0
    # Find the early point
    n = 1
    while hold(n, actual_time) < actual_record:
        n += 1
    # Now that we are there, we go until we can no longer win
    while hold(n, actual_time) > actual_record:
        n += 1
        ways += 1

    return ways


if __name__ == "__main__":
    problem_input = get_problem_input("006.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {first_part(problem_input) == 4811940}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {second_part(problem_input) == 30077773}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
