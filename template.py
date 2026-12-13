from pathlib import Path

from aoc import run_day


def get_problem_input(filename: Path) -> list[str]:
    return filename.read_text(encoding="utf-8").splitlines()


def first_part(problem_input: list[str]) -> int | None:
    pass


def second_part(problem_input: list[str]) -> int | None:
    pass


if __name__ == "__main__":
    run_day(
        get_problem_input,
        first_part,
        second_part,
        expected=(None, None),
    )
