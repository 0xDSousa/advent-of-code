import re
from collections import defaultdict


def solution():
    with open("016.txt", "r") as f:
        data = defaultdict(lambda: dict())
        for line in f:
            m = re.search("(\\d+): (.*)", line.strip())
            key = m.group(1)
            for item in m.group(2).split(", "):
                thing, count = item.split(": ")
                data[key][thing] = int(count)

    findings = {
        "children": 3,
        "cats": 7,
        "samoyeds": 2,
        "pomeranians": 3,
        "akitas": 0,
        "vizslas": 0,
        "goldfish": 5,
        "trees": 5,
        "cars": 2,
        "perfumes": 1,
    }

    # First part is just doing some detective work, layer by layer
    # Since things missing just mean that we don't remember the value
    # on the first pass we extract all of those that match the value
    # or where the value is not present. Repeat the process until
    # only one is left.
    def first_part():
        aunts = set(data)

        for k, v in findings.items():
            tmp = set()
            for aunt in aunts:
                if k in data[aunt]:  # The key is present, check value
                    if v == data[aunt][k]:
                        tmp.add(aunt)
                else:
                    tmp.add(aunt)

            aunts = tmp

        return aunts

    # Second part: just apply different checks
    def second_part():
        aunts = set(data)

        for k, v in findings.items():
            tmp = set()
            for aunt in aunts:
                if k in data[aunt]:
                    if k in {"cats", "trees"}:
                        if data[aunt][k] > v:
                            tmp.add(aunt)
                    elif k in {"pomeranians", "goldfish"}:
                        if data[aunt][k] < v:
                            tmp.add(aunt)
                    elif v == data[aunt][k]:
                        tmp.add(aunt)
                else:
                    tmp.add(aunt)

            aunts = tmp

        return aunts

    return second_part()


if __name__ == "__main__":
    print(solution())
