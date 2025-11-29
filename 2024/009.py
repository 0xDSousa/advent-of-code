import time
from collections import deque


def get_problem_input(filename: str) -> list[int]:
    with open(filename, mode="r", encoding="utf-8") as file:
        return list(map(int, file.readline().strip()))


def parse_diskmap(diskmap: list[int]) -> list[tuple[int, int, int]]:
    disk = []
    file_id = 0
    disk_index = 0
    for index, size in enumerate(diskmap):
        # Free space
        if index % 2:
            disk.append((-1, disk_index, size))
        else:
            disk.append((file_id, disk_index, size))
            file_id += 1
        disk_index += size

    return disk


def compress_disk(disk: list[tuple[int, int, int]]) -> list[tuple[int, int, int]]:
    files_to_compress = deque(disk)
    compressed_disk = []
    while files_to_compress:
        block = files_to_compress.popleft()
        file_id, index, size = block
        if file_id != -1:  # This is a file that is correctly located
            compressed_disk.append(block)
        else:
            while size > 0 and files_to_compress:
                block_to_move = files_to_compress.pop()
                new_id, new_index, new_size = block_to_move
                if (
                    new_id == -1
                ):  # This is space, we don't care about space taken from the right
                    continue
                # Check if there will be size left after moving
                if size > new_size:
                    compressed_disk.append((new_id, index, new_size))
                    size -= new_size
                    index += new_size
                else:  # We move what we can
                    remainder = new_size - size
                    compressed_disk.append((new_id, index, size))
                    if remainder != 0:
                        files_to_compress.append((new_id, new_index, remainder))
                    break

    return compressed_disk


def compress_without_fragmentation(
    disk: list[tuple[int, int, int]],
) -> list[tuple[int, int, int]]:
    for disk_index, file in enumerate(disk[::-1]):
        n = len(disk)
        file_id, index, size = file
        # Spaces are fine
        if file_id == -1:
            continue
        # We have a file, lets go left
        for candidate_index, candidate_block in enumerate(disk[: n - disk_index]):
            new_id, new_index, new_size = candidate_block
            # This is a file already in place, we don't care
            if new_id != -1:
                continue
            # Too big, won't fit
            if new_size < size:
                continue
            # Perfect fit
            if new_size == size:
                disk[disk.index(file)] = (-1, index, size)
                disk[candidate_index] = (file_id, new_index, new_size)
            else:
                disk[disk.index(file)] = (-1, index, size)
                disk[candidate_index] = (file_id, new_index, size)
                disk.insert(
                    candidate_index + 1, (-1, new_index + size, new_size - size)
                )
            break

    return disk


def calculate_checksum(compressed_disk: list[tuple[int, int, int]]) -> int:
    checksum = 0
    for block in compressed_disk:
        file_id, index, size = block
        if file_id == -1:
            continue
        for i in range(index, index + size):
            checksum += file_id * i
    return checksum


def print_diskmap(compressed_disk):
    for block in compressed_disk:
        file_id, index, size = block
        if file_id == -1:
            file_id = "."
        for i in range(index, index + size):
            print(file_id, end="")
    print()


def first_part(diskmap: list[int]) -> int:
    compressed_disk = compress_disk(parse_diskmap(diskmap))
    # print_diskmap(compressed_disk)
    return calculate_checksum(compressed_disk)


def second_part(diskmap: list[int]) -> int:
    compressed_disk = compress_without_fragmentation(parse_diskmap(diskmap))
    # print_diskmap(compressed_disk)
    return calculate_checksum(compressed_disk)


if __name__ == "__main__":
    problem_input = get_problem_input(__file__.replace(".py", ".txt"))
    print("First Part")
    start = time.perf_counter_ns()
    solution = first_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution == 6356833654075}")
    print("===========")
    print("Second Part")
    start = time.perf_counter_ns()
    solution = second_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {solution < 6389915395983}")
    print("===========", end="")
