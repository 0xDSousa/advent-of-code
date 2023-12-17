import re


def solution():
    with open("007.txt", "r") as f:
        data = [line.strip() for line in f]

    def all_wires_sorted(d):
        return all(type(v) == int for v in d.values())

    def process_circuit(wires, v):
        if m := re.match("([a-z0-9]+) -> ([a-z0-9]+)", v):
            return wires[m.group(1)]
        if m := re.match("([a-z0-9]+) AND ([a-z0-9]+)", v):
            a, b = m.group(1), m.group(2)
            if not a.isdigit() and type(a := wires.get(m.group(1))) is not int:
                return v
            if not b.isdigit() and type(b := wires.get(m.group(2))) is not int:
                return v
            return int(a) & int(b)
        if m := re.match("([a-z0-9]+) OR ([a-z0-9]+)", v):
            a, b = m.group(1), m.group(2)
            if not a.isdigit() and type(a := wires.get(m.group(1))) is not int:
                return v

            if not b.isdigit() and type(b := wires.get(m.group(2))) is not int:
                return v
            return int(a) | int(b)
        if m := re.match("NOT ([a-z0-9]+)", v):
            a = m.group(1)
            if not a.isdigit() and type(a := wires.get(m.group(1))) is not int:
                return v
            # Since we are using 16-bit numbers, we need to AND with 0xFFFF
            # or else we just get -x-1 due to integer being signed
            return ~int(a) & 0xFFFF
        if m := re.match("([a-z0-9]+) LSHIFT (\\d+)", v):
            a = m.group(1)
            if not a.isdigit() and type(a := wires.get(m.group(1))) is not int:
                return v
            return int(a) << int(m.group(2))
        if m := re.match("([a-z0-9]+) RSHIFT (\\d+)", v):
            a = m.group(1)
            if not a.isdigit() and type(a := wires.get(m.group(1))) is not int:
                return v
            return int(a) >> int(m.group(2))

        return wires[v]

    def solve_circuit(instructions):
        # We do a first pass over the list and get all wire mappings into a dict
        # We also focus on getting all the wires where a value is being used as input
        wires = dict()
        for instruction in instructions:
            if m := re.match("(\\d+) -> ([a-z]+)", instruction):
                wires[m.group(2)] = int(m.group(1))
            elif m := re.match("(.*) -> ([a-z]+)", instruction):
                wires[m.group(2)] = m.group(1)

        # Now we cycle until every wire is solved
        # Since the circuit is linear, we don't care about the order of operations
        while not all_wires_sorted(wires):
            for k, v in wires.items():
                if type(v) == int:  # This wire is already solved
                    continue
                wires[k] = process_circuit(wires, v)

        return wires

    # Solving the circuit is just a matter of applying each operation
    # until every wire has an integer result
    def first_part():
        return solve_circuit(data)["a"]

    # Second part can be solved by adding a new instruction
    # We link the result from the first part to b and run the circuit again
    def second_part():
        data.append(f"{first_part()} -> b")
        return solve_circuit(data)["a"]

    return second_part()


if __name__ == "__main__":
    print(solution())
