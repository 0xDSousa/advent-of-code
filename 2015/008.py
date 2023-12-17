import string


def solution():
    with open("008.txt", "r") as f:
        data = [line.strip() for line in f]

    def first_part():
        # Using eval() makes this trivial
        return sum((len(x) for x in data)) - sum((len(eval(x)) for x in data))

    def second_part():
        return sum(
            (
                2
                + sum(
                    1 if char in string.ascii_letters + string.digits else 2
                    for char in x
                )
                for x in data
            )
        ) - sum((len(x) for x in data))

    return second_part()


if __name__ == "__main__":
    print(solution())
