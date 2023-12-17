from collections import defaultdict


def solution():
    with open("017.txt", "r") as f:
        data = [(i, int(line.strip())) for i, line in enumerate(f)]

    def distribute_eggnog(value, index, sol, solutions):
        def get_containers(j):
            return data[j + 1 :]

        if solutions is None:
            solutions = list()
            sol = list()

        if sum(sol) == value:
            solutions.append(list(sol))
            return

        if sum(sol) > value:  # Invalid
            return

        for i, container in get_containers(index):
            sol.append(container)
            distribute_eggnog(value, i, sol, solutions)
            sol.pop()

        return solutions

    # This can be solved by backtracking, taking care to only
    # look forward on the container list.
    def first_part():
        return len(distribute_eggnog(150, -1, None, None))

    # We run the algorithm from the first part
    # And iterate over the solutions
    def second_part():
        possibilities = distribute_eggnog(150, -1, None, None)
        counter = defaultdict(lambda: 0)
        for p in possibilities:
            counter[len(p)] += 1

        return counter[min(counter)]

    return second_part()


if __name__ == "__main__":
    print(solution())
