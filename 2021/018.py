import math as m
import re


def solution():
    with open("018.txt", "r") as f:
        data = [line.strip() for line in f]

    def str_addition(a, b):
        return f"[{a},{b}]"

    def compress(s: str):
        def explode(exploder: str):
            def search_left(value, content):
                if match := re.findall("\\d+", content):  # We look for all numbers
                    target = match[-1]  # We get the last one
                    last_index = content.rindex(target)
                    new_value = str(int(target) + int(value))
                    return f"{content[:last_index]}{re.sub(target, new_value, content[last_index:], 1)}"
                else:
                    return content

            def search_right(value, content):
                if match := re.search("\\d+", content):
                    target = match.group(0)
                    new_value = str(int(target) + int(value))
                    return re.sub(target, new_value, content, 1)
                else:
                    return content

            # We go through the string and check for depth counting the number of []
            level = 0
            for index, char in enumerate(exploder):
                if char == "[":
                    level += 1
                elif char == "]":
                    level -= 1

                if level == 5:  # We have just entered a 5 deep pair
                    contents = char
                    i = index + 1
                    while contents[-1] != "]":
                        contents += exploder[i]
                        i += 1
                    left, right = eval(contents)
                    # We go searching left and right for numbers to add them to
                    left_field = search_left(
                        left, exploder[:index]
                    )  # Everything up to the "["
                    right_field = search_right(
                        right, exploder[i:]
                    )  # Everything from the "]" forwards
                    return f"{left_field}0{right_field}"

            return exploder

        def split(splitter: str):
            # We use a regular expression to find a number with two digits
            # We replace it with a pair corresponding to its expansion
            if match := re.search("\\d{2,}", splitter):
                value = int(match.group(0))
                return re.sub(
                    match.group(0),
                    f"[{int(m.floor(value / 2))},{int(m.ceil(value / 2))}]",
                    splitter,
                    count=1,
                )
            return splitter

        ex = explode(s)

        if ex == s:  # We didn't apply any transformations
            return split(s)

        return ex

    def get_magnitude(entry):
        if type(entry) == list:
            return 3 * get_magnitude(entry[0]) + 2 * get_magnitude(entry[1])
        else:
            return entry

    def first_part():
        n = data[0]
        for number in data[1:]:
            n = str_addition(n, number)
            while True:
                parse = compress(n)
                if n == parse:
                    break
                else:
                    n = parse

        return get_magnitude(eval(n))

    def second_part():
        max_magnitude = -1

        for first in data:
            for second in data:
                if first == second:
                    continue
                n = str_addition(first, second)
                while True:
                    parse = compress(n)
                    if n == parse:
                        break
                    else:
                        n = parse

                max_magnitude = max(max_magnitude, get_magnitude(eval(n)))

        return max_magnitude

    return second_part()


if __name__ == "__main__":
    print(solution())
