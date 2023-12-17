import functools
import time
from collections import Counter, namedtuple

Card = namedtuple("Card", ["strength", "face"])
Hand = namedtuple("Hand", ["cards", "bid"])


def get_cards(cards: str) -> list[tuple[int, str]]:
    hand = []
    for card in cards:
        match card:
            case "A":
                hand.append(Card(14, "A"))
            case "K":
                hand.append(Card(13, "K"))
            case "Q":
                hand.append(Card(12, "Q"))
            case "J":
                hand.append(Card(11, "J"))
            case "T":
                hand.append(Card(10, "T"))
            case _:
                hand.append(Card(int(card), card))

    return hand


def get_joker_cards(cards: str) -> list[tuple[int, str]]:
    hand = []
    for card in cards:
        match card:
            case "A":
                hand.append(Card(14, "A"))
            case "K":
                hand.append(Card(13, "K"))
            case "Q":
                hand.append(Card(12, "Q"))
            case "J":
                hand.append(Card(1, "J"))
            case "T":
                hand.append(Card(10, "T"))
            case _:
                hand.append(Card(int(card), card))

    return hand


def get_problem_input(filename):
    with open(filename, "r", encoding="utf-8") as file:
        data = []
        for line in file:
            hand, bid = line.strip().split()
            data.append(Hand(get_joker_cards(hand), int(bid)))
    return data


def sort_hands(hands: list[Hand], scoring_function):
    def sorter(a, b):
        score_a = scoring_function(a)
        score_b = scoring_function(b)
        if score_a > score_b:
            return 1
        if score_b > score_a:
            return -1
        if score_a == score_b:
            for x, y in zip(a.cards, b.cards):
                if x.strength == y.strength:
                    continue
                if x.strength > y.strength:
                    return 1
                else:
                    return -1
            else:
                return 0

    return sorted(hands, key=functools.cmp_to_key(sorter))


def get_hand_score(hand: Hand) -> int:
    faces = [card.face for card in hand.cards]

    counts = Counter(faces)
    # We also need to factor in what are the cards so that two 5 of a Kind are different
    # 5 of a Kind
    if len(counts.keys()) == 1:
        return 7
    # 4 of a Kind
    if 4 in counts.values():
        return 6
    # Full House
    if 3 in counts.values() and 2 in counts.values():
        return 5
    # Three of a Kind
    if 3 in counts.values():
        return 4
    # Pairs and high card
    pairs = 0
    for value in counts.values():
        if value == 2:
            pairs += 1
    return pairs + 1


def get_hand_score_wildcard(hand: Hand) -> int:
    faces = "".join([card.face for card in hand.cards])
    if "J" not in faces:  # No wild cards
        return get_hand_score(hand)

    best_score = get_hand_score(hand)

    for c in ["A", "K", "Q", "T", "9", "8", "7", "6", "5", "4", "3", "2", "1"]:
        new_face = faces.replace("J", c)
        best_score = max(
            get_hand_score(Hand(get_joker_cards(new_face), hand.bid)), best_score
        )

    return best_score


def first_part(data) -> int:
    value = 0
    for index, hand in enumerate(sort_hands(data, get_hand_score)):
        value += (index + 1) * hand.bid
    return value


def second_part(data) -> int:
    value = 0
    for index, hand in enumerate(sort_hands(data, get_hand_score_wildcard)):
        value += (index + 1) * hand.bid
    return value


if __name__ == "__main__":
    problem_input = get_problem_input("007.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {first_part(problem_input) == 249390788}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {second_part(problem_input) == 248750248}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
