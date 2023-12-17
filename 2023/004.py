import time


def get_problem_input(filename):
    cards = {}
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            identifier, numbers = line.strip().split(":")
            _, identifier = identifier.split()
            winning, card = numbers.split(" | ")
            cards[int(identifier)] = (
                list(map(int, winning.strip().split())),
                list(map(int, card.strip().split())),
            )
    return cards


def first_part(cards: dict[str, tuple[list[int], list[int]]]) -> int:
    value = 0
    for card, values in cards.items():
        winning, present = values
        winners = set(winning).intersection(set(present))
        if winners:
            value += 2 ** (len(set(winning).intersection(set(present))) - 1)
    return value


def second_part(cards: dict[str, tuple[list[int], list[int]]]) -> int:
    value = 0
    # We basically need to define how many times we run each card
    runs = {k: 1 for k in cards}
    for card, values in cards.items():
        # Get how many times we run the card
        for run in range(runs[card]):
            winning, present = values
            winners = set(winning).intersection(set(present))
            if winners:
                for n in range(1, len(winners) + 1):
                    runs[card + n] += 1

    return sum(runs.values())


if __name__ == "__main__":
    problem_input = get_problem_input("004.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {first_part(problem_input) == 559667}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {second_part(problem_input) == 1150}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
