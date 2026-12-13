"""Consistent timing, benchmarking, and CLI runner for Advent of Code solutions."""

from __future__ import annotations

import argparse
import copy
import gc
import inspect
import statistics
import time
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from rich.console import Console
from rich.table import Table

ClockFn = Callable[[], int]


@dataclass(frozen=True)
class BenchmarkResult:
    """Result and timing statistics from benchmarking a callable.

    Attributes:
        value: Return value from the final execution of the callable.
        samples_ns: Individual elapsed durations in nanoseconds.
    """

    value: Any
    samples_ns: tuple[int, ...]

    @property
    def runs(self) -> int:
        """Number of timed executions collected."""
        return len(self.samples_ns)

    @property
    def median_ns(self) -> float:
        """Median duration in nanoseconds."""
        return statistics.median(self.samples_ns)

    @property
    def min_ns(self) -> int:
        """Minimum duration in nanoseconds."""
        return min(self.samples_ns)

    @property
    def mean_ns(self) -> float:
        """Arithmetic mean duration in nanoseconds."""
        return statistics.fmean(self.samples_ns)


def format_duration(ns: float) -> str:
    """Format a duration in nanoseconds into a human-readable string."""
    if ns < 1_000:
        return f"{ns:.0f} ns"
    if ns < 1_000_000:
        return f"{ns / 1_000:.2f} µs"
    if ns < 1_000_000_000:
        return f"{ns / 1_000_000:.2f} ms"
    return f"{ns / 1_000_000_000:.3f} s"


def benchmark(
    fn: Callable[..., Any],
    make_args: Callable[[], tuple[Any, ...]] = lambda: (),
    *,
    warmup: int = 1,
    min_runs: int = 5,
    max_runs: int = 100,
    time_budget_s: float = 0.25,
    clock: ClockFn = time.perf_counter_ns,
) -> BenchmarkResult:
    """Measure a callable with warmup, GC isolation, and adaptive repetition.

    Argument construction (such as deep-copying mutable inputs) runs outside the
    timed region so only ``fn`` itself is measured.

    Args:
        fn: The callable to benchmark.
        make_args: Zero-arg factory returning positional arguments for each run.
        warmup: Number of untimed warmup executions before collecting samples.
        min_runs: Minimum timed runs before checking ``time_budget_s`` (ignored
            if a single run already exceeds ``time_budget_s``).
        max_runs: Upper bound on timed runs.
        time_budget_s: Target total measurement time in seconds.
        clock: Nanosecond timer function (e.g. ``time.perf_counter_ns`` or
            ``time.process_time_ns``).

    Returns:
        A ``BenchmarkResult`` holding the return value and nanosecond samples.
    """
    if max_runs < 1:
        raise ValueError("max_runs must be at least 1")

    for _ in range(max(0, warmup)):
        fn(*make_args())

    samples: list[int] = []
    budget_ns: float = time_budget_s * 1_000_000_000
    total_ns = 0
    result: Any = None

    gc.collect()
    gc_was_enabled = gc.isenabled()

    for _ in range(max_runs):
        args = make_args()
        gc.disable()
        start = clock()
        try:
            result = fn(*args)
        finally:
            elapsed = clock() - start
            if gc_was_enabled:
                gc.enable()

        samples.append(elapsed)
        total_ns += elapsed

        if elapsed >= budget_ns:
            break
        if len(samples) >= min_runs and total_ns >= budget_ns:
            break

    return BenchmarkResult(value=result, samples_ns=tuple(samples))


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run and benchmark an Advent of Code solution."
    )
    parser.add_argument(
        "-i",
        "--input",
        type=Path,
        default=None,
        help="Path to input file (defaults to <script>.txt).",
    )
    parser.add_argument(
        "-p",
        "--part",
        type=int,
        choices=(1, 2),
        default=None,
        help="Run only Part 1 or Part 2.",
    )
    parser.add_argument(
        "--once",
        action="store_true",
        help="Run once with no warmup (useful when debugging with print()).",
    )
    parser.add_argument(
        "-r",
        "--runs",
        type=int,
        default=None,
        help="Run an exact number of timed iterations.",
    )
    parser.add_argument(
        "-w",
        "--warmup",
        type=int,
        default=1,
        help="Number of untimed warmup iterations (default: 1).",
    )
    parser.add_argument(
        "--budget",
        type=float,
        default=0.25,
        help="Adaptive benchmark time budget per stage in seconds (default: 0.25).",
    )
    parser.add_argument(
        "--cpu",
        action="store_true",
        help="Use process CPU time (time.process_time_ns) instead of wall time.",
    )
    parser.add_argument(
        "--no-copy",
        action="store_true",
        help="Pass parsed input directly without deep-copying between runs.",
    )
    return parser


def _format_status(answer: Any, expected: Any) -> str:
    if expected is None:
        return "[dim]—[/dim]"
    if answer == expected:
        return "[green]✓[/green]"
    return f"[red]✗ (expected {expected})[/red]"


def run_day(
    parse: Callable[[Path], Any],
    part1: Callable[[Any], Any],
    part2: Callable[[Any], Any],
    *,
    expected: tuple[Any, Any] = (None, None),
    input_file: str | Path | None = None,
    copy_input: bool = True,
    argv: list[str] | None = None,
) -> None:
    """Parse input, benchmark both parts, and display a summary table.

    Args:
        parse: Function taking the input ``Path`` and returning parsed data.
        part1: Solver for Part 1.
        part2: Solver for Part 2.
        expected: Optional ``(part1_expected, part2_expected)`` answers. Use
            ``None`` for parts whose answer is not yet known.
        input_file: Optional default input path. Defaults to the caller script's
            path with a ``.txt`` suffix.
        copy_input: Deep-copy parsed input before each timed solver run so
            in-place mutations cannot leak across iterations or parts.
        argv: Optional CLI argument list (defaults to ``sys.argv[1:]``).
    """
    args = _build_parser().parse_args(argv)

    if args.input is not None:
        input_path = args.input
    elif input_file is not None:
        input_path = Path(input_file)
    else:
        caller_frame = inspect.stack()[1]
        input_path = Path(caller_frame.filename).with_suffix(".txt")

    if not input_path.is_file():
        raise FileNotFoundError(f"Puzzle input file not found: {input_path}")

    clock: ClockFn = time.process_time_ns if args.cpu else time.perf_counter_ns
    clock_label = "process_time_ns" if args.cpu else "perf_counter_ns"

    if args.once:
        warmup, min_runs, max_runs, budget = 0, 1, 1, args.budget
    elif args.runs is not None:
        warmup, min_runs, max_runs, budget = args.warmup, args.runs, args.runs, float("inf")
    else:
        warmup, min_runs, max_runs, budget = args.warmup, 5, 100, args.budget

    use_copy = copy_input and not args.no_copy

    parse_result = benchmark(
        parse,
        lambda: (input_path,),
        warmup=warmup,
        min_runs=min_runs,
        max_runs=max_runs,
        time_budget_s=budget,
        clock=clock,
    )
    problem_input = parse_result.value

    def make_solver_args() -> tuple[Any]:
        return (copy.deepcopy(problem_input) if use_copy else problem_input,)

    rows: list[tuple[str, str, str, BenchmarkResult]] = [
        ("Parse", "[dim]—[/dim]", "[dim]—[/dim]", parse_result)
    ]

    parts: list[tuple[int, str, Callable[[Any], Any], Any]] = [
        (1, "Part 1", part1, expected[0]),
        (2, "Part 2", part2, expected[1]),
    ]
    for part_num, label, solver, exp in parts:
        if args.part is not None and args.part != part_num:
            continue
        res = benchmark(
            solver,
            make_solver_args,
            warmup=warmup,
            min_runs=min_runs,
            max_runs=max_runs,
            time_budget_s=budget,
            clock=clock,
        )
        rows.append((label, str(res.value), _format_status(res.value, exp), res))

    total_median_ns = sum(r.median_ns for _, _, _, r in rows)
    resolved_input = input_path.resolve()

    table = Table(
        title=f"{resolved_input.parent.name}/{resolved_input.stem}",
        caption=f"input: {input_path.name}  •  clock: {clock_label}",
        show_footer=True,
    )
    table.add_column("Stage", style="bold", footer="Total (median)")
    table.add_column("Answer", justify="right")
    table.add_column("Check", justify="center")
    table.add_column("Median", justify="right", style="cyan", footer=format_duration(total_median_ns))
    table.add_column("Min", justify="right", style="dim")
    table.add_column("Runs", justify="right", style="dim")

    for label, answer, status, res in rows:
        min_col = format_duration(res.min_ns) if res.runs > 1 else "—"
        table.add_row(
            label,
            answer,
            status,
            format_duration(res.median_ns),
            min_col,
            str(res.runs),
        )

    Console().print(table)
