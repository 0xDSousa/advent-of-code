import collections
import time
from functools import cmp_to_key


def get_problem_input(
    filename: str,
) -> list[tuple[list, list]]:
    with open(filename, "r", encoding="utf-8") as file:
        data = []
        tmp = []
        for line in file:
            if line := line.strip():
                tmp.append(eval(line))
            else:
                data.append(tuple(tmp))
                tmp = []

        if tmp:
            data.append(tmp)

        return data


def in_order(left, right):
    # Each packet is always a list and appears on its own line.
    left = collections.deque(left)
    right = collections.deque(right)

    while left:
        a = left.popleft()
        if right:
            b = right.popleft()
        else:  # Right list has run out of items while left still has items
            return False

        if type(a) == int:
            if type(b) == int:
                if a < b:
                    return True
                if a > b:
                    return False
            elif type(b) == list:
                comparison = in_order([a], b)
                if comparison is not None:
                    return comparison
        elif type(a) == list:
            if type(b) == int:
                comparison = in_order(a, [b])
                if comparison is not None:
                    return comparison
            elif type(b) == list:
                comparison = in_order(a, b)
                if comparison is not None:
                    return comparison

    else:  # Left ran out of items
        if right:
            return True
        return None


def first_part(data: list[tuple[list, list]]) -> int:
    result = 0
    for index, pair in enumerate(data):
        left, right = pair
        if in_order(left, right):
            result += index + 1

    return result


def second_part(data: list[tuple[list, list]]) -> int:
    def sort_packets(p1, p2):
        if in_order(p1, p2):
            return -1
        else:
            return 1

    # So I have to implement bubble sort?
    packets = []
    for left, right in data:
        packets.append(left)
        packets.append(right)

    packets.append([[2]])
    packets.append([[6]])

    decoded = sorted(packets, key=cmp_to_key(sort_packets))

    return (decoded.index([[2]]) + 1) * (decoded.index([[6]]) + 1)


if __name__ == "__main__":
    problem_input = get_problem_input("013.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {first_part(problem_input) == 5588}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {second_part(problem_input) == 23958}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
