def get_problem_input(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return int(file.readline().strip())


# House 6 gets 120 presents as its divisors are [1,2,3,6]*10
# We can just reduce everything by a factor of 10 to make the bounds easier
# We also don't need to sieve as we can calculate the sum of divisors
# from the prime factorization. So we can craft the smallest number
# that will give uses the target sum.
# 3_600_000 = 2^7 x 3^2 x 5^5
def first_part():
    target = goal // 10
    return target


def second_part():
    pass


if __name__ == "__main__":
    import time
    from pathlib import Path

    problem_input = get_problem_input(f"{Path(__file__).stem}.txt")
    print("First Part")
    start = time.perf_counter_ns()
    solution = first_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 664}")
    print("===========")
    print("Second Part")
    start = time.perf_counter_ns()
    solution = second_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 640}")
