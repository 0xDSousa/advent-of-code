import copy
import time
from dataclasses import dataclass
from math import lcm


@dataclass
class Monkey:
    items: list[int]
    operation: str
    test: int
    true: int
    false: int
    fun = None

    def do_setup(self):
        self.fun = lambda old: eval(self.operation)

    def do_operation(self, n: int) -> int:
        return self.fun(n)

    def do_test(self, n: int) -> bool:
        return n % self.test == 0

    def clear(self):
        self.items = []


def get_problem_input(
    filename: str,
) -> dict[int, Monkey]:
    with open(filename, "r", encoding="utf-8") as file:
        data = {}

        tmp = []
        for line in file:
            if line := line.strip():
                if line.startswith("Monkey"):
                    continue
                elif line.startswith("Starting items:"):
                    line = line.replace("Starting items: ", "")
                    tmp.append(list(map(int, line.split(", "))))
                elif line.startswith("Operation:"):
                    line = line.replace("Operation: new = ", "")
                    tmp.append(line)
                elif line.startswith("Test:"):
                    line = line.replace("Test: divisible by ", "")
                    tmp.append(int(line))
                elif line.startswith("If true"):
                    line = line.replace("If true: throw to monkey ", "")
                    tmp.append(int(line))
                elif line.startswith("If false"):
                    line = line.replace("If false: throw to monkey ", "")
                    tmp.append(int(line))
            else:
                data[len(data.keys())] = Monkey(*tmp)
                tmp = []

        if tmp:
            data[len(data.keys())] = Monkey(*tmp)

        return data


def first_part(data: dict[int, Monkey]) -> int:
    count = {k: 0 for k in data}
    monkeys = copy.deepcopy(data)

    for k, v in monkeys.items():
        v.do_setup()

    for _ in range(20):
        for index, monkey in monkeys.items():
            for item in monkey.items:
                count[index] += 1
                item = monkey.do_operation(item) // 3

                if monkey.do_test(item):
                    monkeys[monkey.true].items.append(item)
                else:
                    monkeys[monkey.false].items.append(item)

            monkey.clear()
    a, b = sorted(count.values())[-2:]
    return a * b


def second_part(data: dict[int, Monkey]) -> int:
    count = {k: 0 for k in data}
    monkeys = copy.deepcopy(data)

    for k, v in monkeys.items():
        v.do_setup()

    modulus = lcm(*[m.test for m in monkeys.values()])

    for _ in range(10_000):
        for index, monkey in monkeys.items():
            for item in monkey.items:
                count[index] += 1
                item = monkey.do_operation(item)

                if monkey.do_test(item):
                    m = monkeys[monkey.true]
                else:
                    m = monkeys[monkey.false]

                m.items.append(item % modulus)

            monkey.clear()

    a, b = sorted(count.values())[-2:]
    return a * b


if __name__ == "__main__":
    problem_input = get_problem_input("011.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {first_part(problem_input) == 55216}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {second_part(problem_input) == 12_848_882_750}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
