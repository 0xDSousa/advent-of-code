import time


def get_problem_input(filename: str) -> list[int]:
    with open(filename, "r", encoding="utf-8") as file:
        fish = list(map(int, file.readline().strip().split(",")))

    return fish


def spawn_fish(fish: list[int], target_days: int) -> int:
    # Preparing the nurseries
    adults = [0, 0, 0, 0, 0, 0, 0]
    nursery = [0, 0, 0, 0, 0, 0, 0]
    juveniles = [0, 0, 0, 0, 0, 0, 0]

    # Initial setup
    for f in fish:
        adults[f % 7] += 1

    generation = 0

    while generation < target_days:
        # Determine who is spawning now
        spawner = generation % 7
        # We retrieve the juveniles from the previous round that are now ready to spawn
        adults[spawner] += juveniles[spawner]
        # We clear the juvenile tank
        juveniles[spawner] = 0
        # We spawn to the nursery
        nursery[(spawner + 2) % 7] += adults[spawner]
        # We replenish our juveniles
        juveniles[spawner] += nursery[spawner]
        # Clean the nursery
        nursery[spawner] = 0
        generation += 1

    return sum(adults) + sum(nursery) + sum(juveniles)


def first_part(fish: list[int]) -> int:
    return spawn_fish(fish, 80)


def second_part(fish: list[int]) -> int:
    return spawn_fish(fish, 256)


if __name__ == "__main__":
    problem_input = get_problem_input("006.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem_input)}")
    end = time.perf_counter_ns()
    # Solving the problem modifies the input
    print(f"Correct: {first_part(problem_input) == 390923}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {second_part(problem_input) == 1749945484935}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
