import re
from collections import defaultdict, namedtuple


def solution():
    with open("019.txt", "r") as f:
        data = defaultdict(lambda: list())
        for line in f:
            if not line.strip():
                calibration = f.readline().strip()
            else:
                m = re.match("(.+) => (.*)", line.strip())
                data[m.group(1)].append(m.group(2))

    def generate_replacements(composition):
        possibilities = set()
        for molecule, replacements in data.items():
            if molecule in composition:  # Molecule is present
                test = composition
                start = 0
                while (i := test.find(molecule, start)) >= 0:
                    # Get the substring
                    head, tail = test[0:i], test[i + len(molecule) :]
                    for replacement in replacements:
                        possibilities.add(f"{head}{replacement}{tail}")
                    start = i + len(molecule)
        return possibilities

    def first_part():
        # We can just blast this through string manipulation
        return len(generate_replacements(calibration))

    # Each molecule transformation is an arch in a graph
    # We want the shortest number of hops between the starting node and the result node
    # Backtracking?
    def second_part():
        Molecule = namedtuple("Molecule", ["composition", "hops"])

        shortest_path = [10**12]

        tested = set()

        def produce_molecule(medicine: Molecule):
            if medicine is None:
                medicine = Molecule("e", 0)

            if medicine.composition == calibration:  # We have done it
                print("GOALS")
                min_hops = min(medicine.hops, shortest_path.pop())
                shortest_path.append(min_hops)
                return

            if len(medicine.composition) > len(
                calibration
            ):  # No replacement will make it smaller
                return

            if (
                medicine.hops > shortest_path[0]
            ):  # We already have more hops than the shortest hop count
                print("FAILURE")
                return

            for candidate in generate_replacements(medicine.composition):
                if candidate in tested:
                    continue
                tmp = Molecule(candidate, medicine.hops + 1)
                tested.add(candidate)
                produce_molecule(tmp)

            return medicine

        produce_molecule(None)

        return shortest_path[0]

    return second_part()


if __name__ == "__main__":
    print(solution())
