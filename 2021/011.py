def solution():
    data = dict()
    with open("011.txt", "r") as f:
        for index, line in enumerate(f):
            data[index] = {i: v for i, v in enumerate(map(int, line.strip()))}

    flashes = 0
    step = 0
    while step < 1_000_000:
        step += 1
        # We create something to mark the octopuses that flashed - a tuple set
        flashed = set()
        flashers = list()
        # First we update every energy level on the grid
        for row in data:
            for column in data[row]:
                data[row][column] += 1
        # We check for flashers
        for row in data:
            for column in data[row]:
                if data[row][column] > 9:
                    flashers.append((row, column))

        # These are the starting flashers that start the chain reaction
        for x, y in flashers:
            flashed.add((x, y))  # This point has already flashed in this step
            points = [(x + a, y + b) for a in [1, -1, 0] for b in [1, -1, 0]]
            for a, b in points:
                if a == x and b == y:  # We are looking at the starting point
                    continue
                if a < 0 or a >= len(data) or b < 0 or b >= len(data[0]):
                    continue
                if (a, b) not in flashed:
                    data[a][b] += 1

                if data[a][b] > 9 and (a, b) not in flashers:
                    flashers.append((a, b))

            data[x][y] = 0

        if len(flashed) == 100:
            return step

    return -1


if __name__ == "__main__":
    print(solution())
