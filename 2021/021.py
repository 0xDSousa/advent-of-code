import itertools as it
from functools import cache


def solution():
    with open("021.txt", "r") as f:
        player_one = int(
            f.readline().strip().replace("Player 1 starting position: ", "")
        )
        player_two = int(
            f.readline().strip().replace("Player 2 starting position: ", "")
        )

    def first_part():
        p_1 = player_one
        p_2 = player_two

        player_one_points = 0
        player_two_points = 0

        dice = iter(it.cycle(range(1, 101)))

        rolls = 0
        while True:
            p_1 = (p_1 + next(dice) + next(dice) + next(dice)) % 10
            rolls += 3
            if p_1 == 0:
                player_one_points += 10
            else:
                player_one_points += p_1

            if player_one_points == 1000:
                break

            p_2 = (p_2 + next(dice) + next(dice) + next(dice)) % 10
            rolls += 3
            if p_2 == 0:
                player_two_points += 10
            else:
                player_two_points += p_2

            if player_two_points == 1000:
                break

        return min(player_one_points, player_two_points) * rolls

    # This can be solved through backtracking as the final solution
    # is built incrementally

    def second_part():
        def play_dice(player, partial=None, solutions=None):
            # Every dice is rolled three times and the solution is incremented

            def get_rolls(rolls=list(it.product([1, 2, 3], repeat=3))):
                return rolls

            @cache
            def get_score(r):
                return sum(map(lambda x: sum(x), r))

            if solutions is None:
                solutions = [0, 0]
                partial = [[], []]  # List of lists

            # Check if current player won
            current_score = get_score(tuple(partial[player]))
            if current_score >= 21:
                solutions[player] += 1
                return

            # Switch players
            player = 0 if player == 1 else 1

            # The other player will roll AT LEAST a 3 (1,1,1)
            # If that guarantees the win, we can return early
            if get_score(tuple(partial[player])) + 3 >= 21:
                solutions[player] += 27  # Each of the universes will lead to a win
                return

            for roll in get_rolls():
                partial[player].append(roll)
                play_dice(player, partial, solutions)
                partial[player].pop()

            return solutions

        return play_dice(0)

    return first_part()


if __name__ == "__main__":
    print(solution())
