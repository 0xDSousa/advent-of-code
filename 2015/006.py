def solution():
    with open("006.txt", "r") as f:
        data = list()
        for line in f:
            instructions = line.strip().split(" ")
            if instructions[0] == "toggle":
                data.append(
                    (
                        instructions[0],
                        tuple(map(int, instructions[1].split(","))),
                        tuple(map(int, instructions[3].split(","))),
                    )
                )
            else:
                data.append(
                    (
                        instructions[1],
                        tuple(map(int, instructions[2].split(","))),
                        tuple(map(int, instructions[4].split(","))),
                    )
                )

    def first_part():
        from collections import Counter

        matrix = {(x, y): False for x in range(1000) for y in range(1000)}
        for op, top, bottom in data:
            if op == "toggle":
                lights = {
                    (x, y): not matrix[(x, y)]
                    for x in range(top[0], bottom[0] + 1)
                    for y in range(top[1], bottom[1] + 1)
                }
            else:
                lights = {
                    (x, y): (True if op == "on" else False)
                    for x in range(top[0], bottom[0] + 1)
                    for y in range(top[1], bottom[1] + 1)
                }
            matrix.update(lights)

        return Counter(matrix.values())[True]

    def second_part():
        matrix = {(x, y): 0 for x in range(1000) for y in range(1000)}
        for op, top, bottom in data:
            if op == "toggle":
                lights = {
                    (x, y): matrix[(x, y)] + 2
                    for x in range(top[0], bottom[0] + 1)
                    for y in range(top[1], bottom[1] + 1)
                }
            else:
                lights = {
                    (x, y): matrix[(x, y)] + 1
                    if op == "on"
                    else max(matrix[(x, y)] - 1, 0)
                    for x in range(top[0], bottom[0] + 1)
                    for y in range(top[1], bottom[1] + 1)
                }
            matrix.update(lights)

        return sum(matrix.values())

    return second_part()


if __name__ == "__main__":
    print(solution())
