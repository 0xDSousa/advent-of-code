def solution():
    from collections import defaultdict

    # For each of the four displays, there will be a code between input and output in the segments
    # The code will be unique for that display
    data = list()
    with open("008.txt", "r") as f:
        for line in f:
            numbers, output = line.strip().split(" | ")
            # We convert letters into numbers: a -> 0, b -> 1, c -> 2, d -> 3, e -> 4, f -> 5, g -> 6
            data.append((numbers.split(" "), output.split(" ")))

    # Lets decode the display
    # First step is to decode the unique representations: 1, 4, 7, 8
    canonical_map = {
        "0": "abcefg",
        "1": "cf",
        "2": "acdeg",
        "3": "acdfg",
        "4": "bcdf",
        "5": "abdfg",
        "6": "abdefg",
        "7": "acf",
        "8": "abcdefg",
        "9": "abcdfg",
    }

    conversion_map = {v: k for k, v in canonical_map.items()}

    def convert(entry, mm):
        def decode(e, m):
            return "".join(sorted((m[x] for x in e)))

        return conversion_map[decode(entry, mm)]

    result = 0

    for numbers, output in data:
        # To speed up the process, we separate them by length
        signals = defaultdict(lambda: list())
        for signal in numbers:
            signals[len(signal)].append(signal)

        candidates = defaultdict(lambda: set())
        mapping = dict()
        # First step is to look for the unique numbers
        # Simplest one is 1 that only has 2 segments

        for signal in signals.get(2):
            for segments in canonical_map["1"]:
                for char in signal:
                    candidates[segments].add(char)

        # With the candidates for 1, we can deduct what does 'a' map to using 7,
        # because it will be the remaining segment
        for signal in signals.get(3):
            for char in signal:
                if char not in candidates["c"] and char not in candidates["f"]:
                    mapping[char] = "a"
                    candidates["a"].add(char)
                    # print(char, "-> a")

        # We can take the 6 figure numbers and figure out the 'f' and 'c' mapping.
        # 0 and 9 will have both c and f candidates in common, but 6 will only have f.
        for signal in signals.get(6):
            if not all(char in signal for char in candidates["f"]):
                for char in set(candidates["f"]):
                    if char in signal:  # We have found f
                        mapping[char] = "f"
                        candidates["f"] = {char}
                        # print(char, "-> f")
                    else:  # We have found c
                        mapping[char] = "c"
                        candidates["c"] = {char}
                        # print(char, "-> c")

        # We now have three mappings in place for a,c and f.
        # We can now look at 5 segment numbers and get candidates for d and g.
        # Our goal is to find the 3 so we look for the a,c and f mappings.
        # Only the 3 will all have all of them.
        for signal in signals.get(5):
            if all(v in signal for v in mapping):
                # We have found a 3
                for char in signal:
                    if char in mapping:  # Already mapped
                        continue
                    candidates["d"].add(char)
                    candidates["g"].add(char)
        # With candidates for d, we can figure out 'd' and 'b' from number 4
        # We can also get 'b' because 3 does not have a 'b' segment
        # Hence the matching candidate has to be 'd'
        # We make a copy of candidates['d']
        for signal in signals.get(4):
            for char in signal:
                if char in mapping:
                    continue
                if char in candidates["d"]:
                    mapping[char] = "d"
                    candidates["d"] = {char}
                    # print(char, "-> d")
                else:
                    mapping[char] = "b"
                    candidates["b"] = {char}
                    # print(char, "-> b")

        # Having 'b', we can now get 'g' from the number 3 again
        for signal in signals.get(5):
            if all(
                v in signal
                for v in candidates["a"]
                .union(candidates["c"])
                .union(candidates["f"])
                .union(candidates["d"])
            ):
                for char in signal:
                    if char in mapping:
                        continue
                    else:
                        mapping[char] = "g"
                        candidates["g"] = {char}
                        # print(char, "-> g")

        # We are only missing the mapping for 'e' that we can get from 8
        for signal in signals.get(7):
            for char in signal:
                if char not in mapping:
                    mapping[char] = "e"
                    candidates["e"] = {char}
                    # print(char, "-> e")

        # Mapping is now done, time to convert the output
        result += int("".join(convert(entry, mapping) for entry in output))
        # print("========")

    return result


if __name__ == "__main__":
    solution()
