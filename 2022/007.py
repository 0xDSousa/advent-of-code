import collections
import time


def get_problem_input(
    filename: str,
) -> list[str]:
    with open(filename, "r", encoding="utf-8") as file:
        return [line.strip() for line in file]


def filesize_sum(current, structure, totals) -> int:
    if s := totals.get(current):
        return s

    contents = structure[current]
    size = 0
    for content in contents:
        if type(content) is tuple:
            size += content[1]
        else:
            size += filesize_sum(content, structure, totals)

    totals[current] = size
    return size


def parse_instructions(commands: list[str]):
    directories = collections.deque()
    files = collections.defaultdict(lambda: set())
    current_key = None
    for entry in commands:
        if entry.startswith("$"):
            if "cd" in entry:
                _, command, directory = entry.split(" ")
                if directory == "..":
                    directories.popleft()
                elif directory == "/":
                    directories.clear()
                    directories.appendleft("/")
                else:
                    directories.appendleft(directory)
            elif "ls" in entry:
                current_key = ".".join(reversed(directories))
        else:
            identifier, target = entry.split(" ")
            if identifier == "dir":
                files[current_key].add(f"{current_key}.{target}")
            else:
                files[current_key].add((target, int(identifier)))

    return files


def first_part(data: list[str]) -> int:
    files = parse_instructions(data)

    totals = {}
    # We pre-calculate the sum of all directories that only contain files
    for k, v in files.items():
        if all(type(x) == tuple for x in v):
            totals[k] = sum(map(lambda t: t[1], v))

    filesize_sum("/", files, totals)

    result = 0
    for k, v in totals.items():
        if v <= 100_000:
            result += v

    return result


def second_part(data: list[str]) -> int:
    files = parse_instructions(data)

    totals = {}
    # We sum all directories that only contain files
    for k, v in files.items():
        if all(type(x) == tuple for x in v):
            totals[k] = sum(map(lambda t: t[1], v))

    filesize_sum("/", files, totals)
    TOTAL_SIZE = 70_000_000
    UNUSED_GOAL = 30_000_000

    UNUSED = TOTAL_SIZE - totals["/"]
    print(UNUSED)

    for k, v in sorted(totals.items(), key=lambda x: x[1]):
        if UNUSED + v >= UNUSED_GOAL:
            return v

    return -1


if __name__ == "__main__":
    problem_input = get_problem_input("007.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {first_part(problem_input) == 1908462}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {second_part(problem_input) == 3979145}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
