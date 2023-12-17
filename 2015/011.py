import itertools as it
import string


def solution():
    with open("011.txt", "r") as f:
        data = f.readline().strip()

    def meets_requirements(password: str):
        if "i" in password or "o" in password or "l" in password:
            return False

        triples = [
            "".join(t)
            for t in zip(
                string.ascii_lowercase,
                string.ascii_lowercase[1:],
                string.ascii_lowercase[2:],
            )
        ]

        if not any(t in password for t in triples):
            return False

        pairs = [f"{char}{char}" for char in string.ascii_lowercase]

        pair_count = sum(1 if pair in password else 0 for pair in pairs)

        if pair_count < 2:
            return False

        return True

    # Using a generator expression we can an infinite cycle
    # This saves on memory
    def get_letter():
        return iter(it.cycle(string.ascii_lowercase))

    # Using the generator expressions, this becomes quite fast
    def increment(password, providers):
        while True:
            # Go to the last one on the right
            index = -1
            password[index] = next(providers[index])

            while True:
                if password[index] == "a":  # We have looped around
                    index -= 1
                    password[index] = next(providers[index])
                else:
                    break

            yield "".join(password)

    def find_password(seed):
        rotators = list()
        for char in seed:
            r = get_letter()
            while next(r) != char:
                pass
            # This is now set to the letter
            rotators.append(r)

        password_generator = increment(list(seed), rotators)
        while True:
            candidate = next(password_generator)
            if meets_requirements(candidate):
                return candidate

        return None

    def first_part():
        return find_password(data)

    def second_part():
        seed = first_part()
        return find_password(seed)

    return second_part()


if __name__ == "__main__":
    print(solution())
