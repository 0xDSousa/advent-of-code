def solution():
    from collections import Counter, defaultdict

    with open("014.txt", "r") as f:
        polymer = list(f.readline().strip())
        rules = dict()
        for line in f:
            if q := line.strip():
                a, b = q.strip().split(" -> ")
                rules[a[0], a[1]] = b

    # This works well enough for the first run
    def first_part():
        steps = 0
        while steps < 10:
            steps += 1
            tmp = list()
            for i, value in enumerate(polymer):
                if i + 1 < len(polymer):  # We still have a pair
                    key = f"{value}{polymer[i + 1]}"
                    tmp.append(value)
                    if key in rules:
                        tmp.append(rules[key])
                else:
                    tmp.append(value)
            polymer = tmp

        result = Counter(polymer).most_common()
        return result[0][1] - result[-1][1]

    # The important insight here is that the insertion is in the middle of the original elements
    # So each pair creates two new pairs but disappears

    pair_counter = defaultdict(lambda: 0)
    elements = defaultdict(lambda: 0)
    # We add the starting pairs
    for i, value in enumerate(polymer):
        elements[value] += 1
        if i + 1 < len(polymer):
            pair_counter[value, polymer[i + 1]] += 1

    steps = 0
    while steps < 40:
        # print(pair_counter)
        steps += 1
        # We iterate over the original pairs
        polymer_state = list(pair_counter.keys())
        tmp = defaultdict(lambda: 0)
        for pair in polymer_state:
            count = pair_counter[pair]
            if not count:
                continue
            if pair in rules:
                fst, snd = pair
                element = rules[pair]
                elements[element] += count
                tmp[fst, element] += count
                tmp[element, snd] += count
                # The original pair is removed because a value is inserted in the middle
                pair_counter[pair] -= count

        # We add the new pairs to the counter only after running all the original pairs
        for k, v in tmp.items():
            if v:
                pair_counter[k] += v

    return max(elements.values()) - min(elements.values())


if __name__ == "__main__":
    print(solution())
