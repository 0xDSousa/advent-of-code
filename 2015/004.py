def solution():
    import hashlib

    with open("004.txt", "r") as f:
        data = f.readline().strip()

    def first_part():
        counter = 0
        value = ""
        while value[:5] != "00000":
            counter += 1
            h = hashlib.md5()
            h.update(str.encode(f"{data}{counter}"))
            value = h.hexdigest()
        return counter

    def second_part():
        counter = 0
        value = ""
        while value[:6] != "000000":
            counter += 1
            h = hashlib.md5()
            h.update(str.encode(f"{data}{counter}"))
            value = h.hexdigest()
        return counter

    return second_part()


if __name__ == "__main__":
    print(solution())
