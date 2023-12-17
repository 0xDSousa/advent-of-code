from functools import cache


def solution():
    def first_part():
        @cache
        def get_value(n):
            return (n * 252533) % 33554393

        seed = 20151125

        x, y = 1, 1
        row = 1
        value = seed
        while True:
            if x == 2947 and y == 3029:
                return value

            value = get_value(value)
            x -= 1
            if x == 0:
                row += 1
                x = row
                y = 1
            else:
                y += 1

        return -1

    def second_part():
        pass

    return first_part()


if __name__ == "__main__":
    print(solution())
