import time


def get_problem_input(filename):
    with open(filename, "r", encoding="utf-8") as file:
        _, seeds = file.readline().strip().split(":")
        seeds = list(map(int, seeds.split()))
        almanac = {}
        data = [line for line in file.readlines()][1:]

        worker = iter(data)

        try:
            while True:
                line = next(worker)
                if line.strip().endswith("map:"):
                    tmp = []
                    almanac[line[:-2]] = tmp
                    while True:
                        t = next(worker)
                        if t.strip():
                            tmp.append(tuple(map(int, t.strip().split())))
                        else:
                            break
        except StopIteration:
            pass

        return seeds, almanac


def first_part(data) -> int:
    seeds, almanac = data
    value = 1_000_000_000
    for seed in seeds:
        index = seed
        for mapping, pages in almanac.items():
            for page in pages:
                origin, source, size = page  # Ranges are INCLUSIVE of the number
                if source <= index <= source + size - 1:
                    index = origin + (index - source)
                    break

        value = min(value, index)
    return value


def second_part(data) -> int:
    # We need to compose the maps f(g(x))
    seeds, almanac = data
    # Batch the seeds into groups of two
    paired_seeds = list(zip(*(iter(seeds),) * 2))

    def track_seed(location) -> int:
        # The trick here is to work backwards and go up the map! Figure out the lowest soil value that matches a seed.
        index = int(location)
        for mapping, pages in reversed(almanac.items()):
            for page in pages:
                origin, source, size = page  # Ranges are INCLUSIVE of the number
                if origin <= index <= origin + size - 1:
                    index = source + (index - origin)
                    break

        # We go up the map, now we check if it matches a seed range
        for starter, size in paired_seeds:
            if starter <= index <= starter + size - 1:
                return location
        return -1

    soil = 0
    step = 10
    while track_seed(soil) < 0:
        soil += step
        step += 10

    upper_bound = soil

    step = 10

    while track_seed(soil) > 0:
        soil -= step
        step *= 10

    for n in range(soil, upper_bound):
        if track_seed(n) > 0:
            return n


if __name__ == "__main__":
    problem_input = get_problem_input("005.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {first_part(problem_input) == 226172555}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {second_part(problem_input) == 47909639}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
