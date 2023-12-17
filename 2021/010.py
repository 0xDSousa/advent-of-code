def solution():
    with open("010.txt", "r") as f:
        data = [line.strip() for line in f]

    def get_points(c):
        if c == ")":
            return 1
        if c == "]":
            return 2
        if c == "}":
            return 3
        if c == ">":
            return 4

    def check_match(s):
        return s in {"()", "[]", "{}", "<>"}

    def pair_check(s):
        queue = list()
        for char in s:
            if char in {"(", "{", "[", "<"}:
                queue.append(char)
            else:
                c = queue.pop()
                if not check_match(c + char):
                    return get_points(char)
        return 0

    def pair_making(s):
        completion = list()
        queue = list()
        for char in s:
            if char in {"(", "{", "[", "<"}:
                queue.append(char)
            else:
                c = queue.pop()
                assert check_match(c + char), "This should match!"

        while queue:  # We still have elements
            c = queue.pop()
            if c == "(":
                completion.append(")")
            if c == "[":
                completion.append("]")
            if c == "{":
                completion.append("}")
            if c == "<":
                completion.append(">")

        score = 0
        for char in completion:
            score *= 5
            score += get_points(char)

        return score

    data = [entry for entry in data if not pair_check(entry)]

    result = list()
    for entry in data:
        result.append(pair_making(entry))

    return sorted(result)[len(result) // 2]


if __name__ == "__main__":
    print(solution())
