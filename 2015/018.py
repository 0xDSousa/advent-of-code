import copy


def solution():
    valid_points = frozenset((x, y) for x in range(100) for y in range(100))

    def get_neighbours(x, y, valid=valid_points):
        return [
            t
            for t in (
                (x - 1, y - 1),
                (x - 1, y),
                (x - 1, y + 1),
                (x, y - 1),
                (x, y + 1),
                (x + 1, y - 1),
                (x + 1, y),
                (x + 1, y + 1),
            )
            if t in valid
        ]

    with open("018.txt", "r") as f:
        data = dict()
        for i, line in enumerate(f):
            for j, char in enumerate(line.strip()):
                if char == "#":
                    data[(i, j)] = 1  # Light
                else:
                    data[(i, j)] = 0  # Darkness

    def run_step(lights):
        tmp = dict()
        for p in valid_points:
            x, y = p
            surrounding_lights = sum(lights[t] for t in get_neighbours(x, y))
            if lights[p]:  # Light is ON
                if surrounding_lights == 2 or surrounding_lights == 3:
                    tmp[p] = 1
                else:
                    tmp[p] = 0
            else:
                if surrounding_lights == 3:
                    tmp[p] = 1
                else:
                    tmp[p] = 0
        return tmp

    # Simple iterative process, using extra memory for the state
    def first_part():
        lights = copy.deepcopy(data)

        steps = 100
        for _ in range(steps):
            lights = run_step(lights)
        return sum(lights.values())

    # We simply ensure that the four corners are always 1 at the end of every step
    def second_part():
        lights = copy.deepcopy(data)

        # We set the four corners ON even if they are OFF
        lights[(0, 0)] = 1
        lights[(0, 99)] = 1
        lights[(99, 0)] = 1
        lights[(99, 99)] = 1

        steps = 100
        for _ in range(steps):
            lights = run_step(lights)

            # Just blindly set the four corners to ON
            lights[(0, 0)] = 1
            lights[(0, 99)] = 1
            lights[(99, 0)] = 1
            lights[(99, 99)] = 1

        return sum(lights.values())

    return second_part()


if __name__ == "__main__":
    print(solution())
