import time


def get_problem_input(filename: str) -> list[list[int]]:
    with open(filename, "r", encoding="utf-8") as file:
        data = list(map(lambda x: list(map(int, list(x.strip()))), file.readlines()))

    return data


def first_part(data: list[list[int]]) -> int:
    # Get the first number
    base = data[0]

    # We sum all the numbers, accumulating the columns over the rows
    for entry in data[1:]:
        base = list(map(lambda t: t[0] + t[1], zip(base, entry)))

    # If the result in a column is larger than 500 (a majority of rows), then the dominant number is 1
    # else, it's zero
    threshold = len(data) // 2
    gamma = int("".join("0" if x < threshold else "1" for x in base), 2)
    epsilon = int("".join("1" if x < threshold else "0" for x in base), 2)

    return gamma * epsilon


def second_part(data: list[list[int]]) -> int:
    def reduction(numbers: list[list[int]], index: int, most_common: bool = True):
        # Only one number left, list has been reduced
        if len(numbers) == 1:
            return int("".join(map(str, numbers[0])), 2)

        count = 0
        one_bit = []
        zero_bit = []

        for number in numbers:
            if number[index] == 1:
                count += 1
                one_bit.append(number)
            else:
                zero_bit.append(number)

        # Most common is for oxygen
        # Least common is for C02
        # Dominant bit is 1
        if count >= (len(numbers) / 2):
            if most_common:
                return reduction(one_bit, index + 1, most_common)
            else:
                return reduction(zero_bit, index + 1, most_common)
        else:
            if most_common:
                return reduction(zero_bit, index + 1, most_common)
            else:
                return reduction(one_bit, index + 1, most_common)

    return reduction(data, 0, True) * reduction(data, 0, False)


if __name__ == "__main__":
    problem_input = get_problem_input("003.txt")
    print("First Part")
    start = time.perf_counter_ns()
    print(f"Answer: {first_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {first_part(problem_input) == 4001724}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print("===========\nSecond Part")
    start = time.perf_counter_ns()
    print(f"Answer: {second_part(problem_input)}")
    end = time.perf_counter_ns()
    print(f"Correct: {second_part(problem_input) == 587895}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds", end="")
