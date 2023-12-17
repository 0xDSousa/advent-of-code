def solution():
    with open("010.txt", "r") as f:
        data = f.readline().strip()

    def encode(s: str):
        result = list()

        tmp = None

        for char in s:
            if tmp is None:
                tmp = list(char)
            elif char == tmp[-1]:
                tmp.append(char)
            else:
                result.append(f"{len(tmp)}{tmp[0]}")
                tmp = list(char)

        if tmp:
            result.append(f"{len(tmp)}{tmp[0]}")
        return "".join(result)

    def first_part():
        sequence = data
        rounds = 0
        while rounds < 40:
            rounds += 1
            sequence = encode(sequence)

        return len(sequence)

    def second_part():
        sequence = data
        rounds = 0
        while rounds < 50:
            rounds += 1
            sequence = encode(sequence)

        return len(sequence)

    return second_part()


if __name__ == "__main__":
    print(solution())
