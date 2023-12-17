def solution():
    import re

    with open("017.txt", "r") as f:
        coordinates = f.readline().strip()
        configuration = re.search(
            "x=(-?\\d+)..(-?\\d+). y=(-?\\d+)..(-?\\d+)", coordinates
        )
        if configuration:
            min_x = int(configuration.group(1))
            max_x = int(configuration.group(2))
            min_y = int(configuration.group(3))
            max_y = int(configuration.group(4))

    def on_target(x, y):
        return min_x <= x <= max_x and min_y <= y <= max_y

    def off_target(x, y):
        return x > max_x or y < min_y

    def first_part():
        # Reasonable velocity is that max will be the min_x coordinate as after one step it will reach the boundary
        velocities = [
            (a, b) for a in range(1, max_x + 1) for b in range(-abs(min_y), abs(min_y))
        ]
        result = -1_000_000
        for x, y in velocities:
            a, b = 0, 0
            max_height = -1_000_000
            while not off_target(a, b):
                a += x
                b += y
                max_height = max(b, max_height)
                if x < 0:
                    x += 1
                elif x > 0:
                    x -= 1
                y -= 1
                if on_target(a, b):
                    result = max(max_height, result)
                    break

        return result

    def second_part():
        velocities = [
            (a, b) for a in range(1, max_x + 1) for b in range(-abs(min_y), abs(min_y))
        ]
        result = 0
        for x, y in velocities:
            a, b = 0, 0
            while not off_target(a, b):
                a += x
                b += y
                if x < 0:
                    x += 1
                elif x > 0:
                    x -= 1
                y -= 1
                if on_target(a, b):
                    result += 1
                    break

        return result

    return second_part()


if __name__ == "__main__":
    print(solution())
