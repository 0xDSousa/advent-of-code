def solution():
    points = set()
    instructions = list()

    with open("013.txt", "r") as f:
        for line in f:
            if line.startswith("fold"):
                instructions.append(line.strip()[11:].split("="))
            elif line.strip():
                points.add(tuple(map(int, line.strip().split(","))))

    def gather_points(p, i):
        a, v = i
        v = int(v)
        if a == "y":
            return {t for t in p if t[1] > v}
        else:
            return {t for t in p if t[0] > v}

    for instruction in instructions:
        targets = gather_points(points, instruction)
        tmp = points.difference(
            targets
        )  # These are the points that will not be affected
        axis, value = instruction
        value = int(value)
        if axis == "y":  # We are folding up - apply reflection on axis and add offset
            for x, y in targets:
                tmp.add((x, -y + value * 2))
        else:
            for x, y in targets:
                tmp.add((-x + value * 2, y))
        points = tmp

    min_x = min([x for x, y in points])
    max_x = max([x for x, y in points])
    min_y = min([y for x, y in points])
    max_y = max([y for x, y in points])

    # Take care to use the correct visualization
    # Coordinates start on the top left, not bottom right
    representation = ""
    for x in range(min_y - 5, max_y + 5):
        for y in range(min_x - 5, max_x + 5):
            if (y, x) in points:
                representation += "█"
            else:
                representation += "░"
        representation += "\n"

    return representation


if __name__ == "__main__":
    print(solution())
