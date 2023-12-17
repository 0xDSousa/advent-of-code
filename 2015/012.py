import json
import re


def solution():
    with open("012.txt", "r") as f:
        data = f.readline().strip()

    # The first part can be solved with regular expressions
    # Traversing this as a string is much easier than loading it as a JSON object
    # and calling a recursive function over it
    def first_part():
        return sum(map(int, re.findall("(-?\\d+)", data)))

    # For the second part, recursive is the best choice
    # We are looking for a property with the value red
    # So if the property key is "red", we still process it
    def second_part():
        def sum_elements(element):
            # It's a string - we don't care about its value
            if type(element) == str:
                return 0

            if type(element) == int:
                return element

            # Red check in dictionary
            if type(element) == dict:
                if "red" in element.values():
                    return 0
                else:
                    return sum(sum_elements(v) for v in element.values())

            # We have an array
            return sum(sum_elements(v) for v in element)

        content = json.loads(data)

        return sum_elements(content)

    return second_part()


if __name__ == "__main__":
    print(solution())
