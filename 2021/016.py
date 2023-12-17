def solution():
    from collections import defaultdict, namedtuple

    # This will need a linear parser because we only get one JUMBO packet
    # and whatever comes next is encoded within said packet
    with open("016.txt", "r") as f:
        data = f.readline().strip()

    Packet = namedtuple(
        "Packet",
        field_names=[
            "version",
            "type_id",
            "length_type_id",
            "length",
            "payload",
            "parent",
        ],
    )

    conversion = {
        "0": "0000",
        "1": "0001",
        "2": "0010",
        "3": "0011",
        "4": "0100",
        "5": "0101",
        "6": "0110",
        "7": "0111",
        "8": "1000",
        "9": "1001",
        "A": "1010",
        "B": "1011",
        "C": "1100",
        "D": "1101",
        "E": "1110",
        "F": "1111",
    }

    # Watch out for left padding!
    def hex2bin(s, c=conversion):
        return "".join(c[char] for char in s)

    packets = list()

    # This function simply parses the next packet and returns the packet length in bits
    def parse_packet_versions(packet: str, parent):
        i = 0
        version = int(packet[i : i + 3], 2)
        i += 3
        type_id = int(packet[i : i + 3], 2)
        i += 3

        if type_id == 4:  # This is a literal data point
            tmp = list()
            while True:
                number = packet[i : i + 5]
                tmp.append(number[1:])
                i += 5
                if number.startswith("0"):  # Final chunk
                    break
            packets.append(
                Packet(version, type_id, -1, 1, int("".join(tmp), 2), parent)
            )
        else:
            length_type_id = packet[i]
            i += 1
            if length_type_id == "0":
                # Next 15 bits are the length
                packet_bit_length = int(packet[i : i + 15], 2)
                i += 15

                pp = Packet(
                    version,
                    type_id,
                    length_type_id,
                    packet_bit_length,
                    packet[i : i + packet_bit_length],
                    parent,
                )
                packets.append(pp)
                # Parse the payload
                payload = packet[i : i + packet_bit_length]
                parse_count = 0
                while parse_count < packet_bit_length:
                    parse_count += parse_packet_versions(payload[parse_count:], id(pp))
                i += packet_bit_length
            elif length_type_id == "1":
                # Next 11 bits are the number of sub-packets
                packet_count = int(packet[i : i + 11], 2)
                i += 11
                # Appends itself
                pp = Packet(
                    version, type_id, length_type_id, packet_count, packet[i:], parent
                )
                packets.append(pp)
                for k in range(packet_count):
                    i += parse_packet_versions(packet[i:], id(pp))
            else:
                raise Exception("Problem parsing length type ID")

        return i

    def first_part():
        test = {
            "D2FE28": 6,
            "38006F45291200": 13,
            "EE00D40C823060": 13,
            "8A004A801A8002F478": 16,
            "620080001611562C8802118E34": 12,
            "C0015000016115A2E0802F182340": 23,
            "A0016C880162017C3686B18A3D4780": 31,
        }

        parse_packet_versions(hex2bin(data), None)

        for p in packets:
            print(p)

        return sum(p.version for p in packets)

    def second_part():
        test = {
            "C200B40A82": 3,
            "04005AC33890": 54,
            "880086C3E88112": 7,
            "CE00C43D881120": 9,
            "D8005AC2A8F0": 1,
            "F600BC2D8F": 0,
            "9C005AC2F8F0": 0,
            "9C0141080250320F1802104A08": 1,
        }

        parse_packet_versions(hex2bin(data), None)

        package_tree = defaultdict(lambda: list())

        package_lookup = dict()

        for p in packets:
            root = id(p)
            package_lookup[root] = p
            for q in packets:
                if q.parent == root:
                    package_tree[root].append(q)

        # for k, v in package_tree.items():
        #     print(k, v)
        #     print(package_lookup[k])

        # With the tree built we process
        def get_score(node: Packet):
            operation = node.type_id
            dependents = package_tree[id(node)]

            if operation == 0:
                return sum(get_score(p) for p in dependents)
            elif operation == 1:
                value = 1
                for p in dependents:
                    value *= get_score(p)
                return value
            elif operation == 2:
                return min(get_score(p) for p in dependents)
            elif operation == 3:
                return max(get_score(p) for p in dependents)
            elif operation == 4:
                return node.payload
            elif operation == 5:
                assert len(dependents) == 2
                return 1 if get_score(dependents[0]) > get_score(dependents[1]) else 0
            elif operation == 6:
                assert len(dependents) == 2
                return 1 if get_score(dependents[0]) < get_score(dependents[1]) else 0
            else:
                assert len(dependents) == 2
                return 1 if get_score(dependents[0]) == get_score(dependents[1]) else 0

        # We do a first pass and resolve all of those who only have literals
        tree_root = None
        for p in packets:
            if p.parent is None:
                tree_root = p

        return get_score(tree_root)

    return second_part()


if __name__ == "__main__":
    print(solution())
