import time


def get_problem_input(filename: str) -> tuple[list[int], list[list[list[int]]]]:
    with open(filename, "r", encoding="utf-8") as file:
        numbers = list(map(int, file.readline().split(",")))
        data = []
        temp = []
        # A bingo card is a 5x5 matrix
        for line in file:
            if not line.strip():  # Empty line separating cards
                if temp:  # Card has been completed
                    data.append(temp)
                temp = []
            else:
                temp.append(list(map(int, line.strip().split())))

        if temp:
            data.append(temp)

    return numbers, data


def mark_number(card: list[list[int]], number: int):
    for row in card:
        if number in row:
            row[row.index(number)] = 0


def check_bingo_card(card: list[list[int]]) -> bool:
    for row in card:
        if not any(row):
            return True
    for entry in zip(*card):
        if not any(entry):
            return True

    return False


def first_part(numbers: list[int], cards: list[list[list[int]]]) -> int:
    for number in numbers:
        for card in cards:
            mark_number(card, number)

        # Check for winners
        for card in cards:
            if check_bingo_card(card):
                return number * sum(sum(row) for row in card)

    return -1


def second_part(numbers: list[int], cards: list[list[list[int]]]) -> int:
    completed_cards = [False] * len(cards)

    for number in numbers:
        for card in cards:
            mark_number(card, number)

        # Now we check each card
        for index, card in enumerate(cards):
            if not completed_cards[index] and check_bingo_card(card):
                completed_cards[index] = True

            if all(completed_cards):  # That was the last one!
                return number * sum(sum(row) for row in card)

    return -1


if __name__ == "__main__":
    problem_input = get_problem_input("004.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(*problem_input)}")
    end = time.perf_counter_ns()
    # Solving the problem modifies the input
    print(f"Correct: {first_part(*get_problem_input('004.txt')) == 2745}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(*problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {second_part(*get_problem_input('004.txt')) == 6594}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
