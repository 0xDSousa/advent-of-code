import time
from collections import Counter
from pathlib import Path

from aoc import run_day


def get_problem_input(filename: Path) -> list[int]:
    with open(filename, mode="r", encoding="utf-8") as file:
        data = [int(line) for line in file.readlines()]
        return data

def first_part(ids: list[int]) -> int:
    a,b,c = Counter(ids).most_common(3)
    return a[0]*b[0]*c[0]


def second_part(ids:  list[int]) -> int:
    counter =Counter(ids)
    *_, a,b,c = counter.most_common(len(counter))
    return a[0] * b[0] * c[0]


if __name__ == "__main__":
    run_day(
        get_problem_input,
        first_part,
        second_part,
        expected=(99912526, 544753692),
    )
