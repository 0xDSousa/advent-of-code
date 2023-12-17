def solution():
    with open("020.txt", "r") as f:
        encoding = f.readline().strip()
        f.readline()
        data = set()
        for i, line in enumerate(f):
            for j, char in enumerate(line.strip()):
                if char == "#":
                    data.add((i, j))

    def get_neighbours(x, y):
        return [
            (x - 1, y - 1),
            (x - 1, y),
            (x - 1, y + 1),
            (x + 1, y - 1),
            (x, y),
            (x + 1, y + 1),
            (x + 1, y - 1),
            (x + 1, y),
            (x + 1, y + 1),
        ]

    def get_bounding_box(points):
        min_x = min(points, key=lambda t: t[0])[0] - 1
        max_x = max(points, key=lambda t: t[0])[0] + 1
        min_y = min(points, key=lambda t: t[1])[1] - 1
        max_y = max(points, key=lambda t: t[1])[1] + 1
        return min_x, max_x, min_y, max_y

    def first_part():
        points = set(data)
        enhancements = 0
        while enhancements < 3:
            enhancements += 1
            tmp = set()
            min_x, max_x, min_y, max_y = get_bounding_box(points)
            for x in range(min_x - 5, max_x + 5):
                for y in range(min_y - 5, max_y + 5):
                    # We check the neighbours in the original image
                    indexer = int(
                        "".join(
                            ["1" if n in points else "0" for n in get_neighbours(x, y)]
                        ),
                        2,
                    )
                    if encoding[indexer] == "#":
                        tmp.add((x, y))
            points = tmp

        return len(points)

    def second_part():
        pass

    return first_part()


if __name__ == "__main__":
    print(solution())
