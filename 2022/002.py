import time


def get_problem_input(filename: str) -> list[tuple[str, str]]:
    with open(filename, "r", encoding="utf-8") as file:
        return [tuple(line.strip().split(" ")) for line in file]


# A is Rock, B is Paper, C is Scissors
def get_score(player: str, opponent: str) -> int:
    counter = {"A": "B", "B": "C", "C": "A"}
    scores = {"A": 1, "B": 2, "C": 3}

    if player == opponent:
        return 3 + scores[player]

    return scores[player] if opponent == counter[player] else 6 + scores[player]


def get_play(strategy: str, opp: str) -> str:
    counter = {"A": "B", "B": "C", "C": "A"}
    match strategy:
        case "X":
            return counter[counter[opp]]
        case "Y":
            return opp
        case "Z":
            return counter[opp]


# X is Rock, Y is Paper, Z is Scissors
def first_part(data: list[tuple[str, str]]) -> int:
    strategy = {"X": "A", "Y": "B", "Z": "C"}

    result = 0
    for opponent, you in data:
        result += get_score(strategy[you], opponent)

    return result


# X is Losing, Y is Drawing, Z is Winning
def second_part(data: list[tuple[str, str]]) -> int:
    result = 0
    for opponent, you in data:
        result += get_score(get_play(you, opponent), opponent)

    return result


if __name__ == "__main__":
    problem_input = get_problem_input("002.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {first_part(problem_input) == 13052}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {second_part(problem_input) == 13693}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
