import string


def solution():
    with open("005.txt", "r") as f:
        data = [line.strip() for line in f]

    def is_nice(s: str):
        from collections import Counter

        if "ab" in s or "cd" in s or "pq" in s or "xy" in s:
            return False

        doubles = [x + x for x in string.ascii_lowercase]
        if not any(d in s for d in doubles):
            return False

        vowels = Counter(s)

        return (
            vowels["a"] + vowels["e"] + vowels["i"] + vowels["o"] + vowels["u"]
        ) >= 3

    def is_nicer(s: str):
        # First check for digraphs

        i = 0
        digraph = False

        while len(s[i:]) >= 2:
            g = s[i : i + 2]
            if g in s[i + 2 :]:  # Check if it shows up again
                digraph = True
                break
            i += 1

        if digraph:
            i = 0
            while (i + 2) < len(s):
                if s[i] == s[i + 2]:
                    return True
                i += 1

        return False

    def first_part():
        return sum([1 if is_nice(s) else 0 for s in data])

    def second_part():
        return sum([1 if is_nicer(s) else 0 for s in data])

    return second_part()


if __name__ == "__main__":
    print(solution())
