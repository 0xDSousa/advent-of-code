def solution():
    data = dict()

    with open("009.txt", "r") as f:
        for index, line in enumerate(f):
            data[index] = {i: v for i, v in enumerate(map(int, line.strip()))}

    def check_up(x, y, d=data):
        try:
            return d[x - 1][y] > d[x][y]
        except KeyError:
            return True

    def check_left(x, y, d=data):
        try:
            return d[x][y - 1] > d[x][y]
        except KeyError:
            return True

    def check_right(x, y, d=data):
        try:
            return d[x][y + 1] > d[x][y]
        except KeyError:
            return True

    def check_down(x, y, d=data):
        try:
            return d[x + 1][y] > d[x][y]
        except KeyError:
            return True

    basins = list()

    for i, p in enumerate(data):
        for j, q in enumerate(data[i]):
            if all(
                [check_up(i, j), check_down(i, j), check_left(i, j), check_right(i, j)]
            ):
                basins.append((i, j))

    visited = set()

    def fill(t, d=data):
        if t in visited:
            return 0
        else:
            visited.add(t)

        a, b = t

        if a < 0 or a >= len(data) or b < 0 or b >= len(data[0]) or d[a][b] == 9:
            return 0

        return (
            1
            + fill((a + 1, b))
            + fill((a - 1, b))
            + fill((a, b + 1))
            + fill((a, b - 1))
        )

    # Now we call flood fill. Since all other locations will always be part of exactly one basin,
    # we don't have to mind if basins run into each other

    sizes = list()
    for basin in basins:
        sizes.append(fill(basin))

    one, two, three = sorted(sizes)[-3:]

    return one * two * three


if __name__ == "__main__":
    print(solution())
