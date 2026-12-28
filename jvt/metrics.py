"""Metrics for two raters, plain Python. True means "accept", False means "reject", None means "no verdict".

`pairs` is always a list of (label, verdict), one pair per solution, without None.
"""
from __future__ import annotations

import random
from collections.abc import Callable, Sequence
from math import comb, sqrt

Pair = tuple[bool, bool]
Interval = tuple[float, float]


def majority(verdicts: Sequence[bool | None]) -> bool | None:
    """The more common valid verdict. None if there is no valid one, or a tie."""
    accepts = sum(v is True for v in verdicts)
    rejects = sum(v is False for v in verdicts)
    if accepts == rejects:
        return None
    return accepts > rejects


def agreement(pairs: Sequence[Pair]) -> tuple[int, int]:
    return sum(label == verdict for label, verdict in pairs), len(pairs)


def false_accepts(pairs: Sequence[Pair]) -> tuple[int, int]:
    """(wrong solutions accepted, wrong solutions)"""
    wrong = [verdict for label, verdict in pairs if not label]
    return sum(wrong), len(wrong)


def false_rejects(pairs: Sequence[Pair]) -> tuple[int, int]:
    """(correct solutions rejected, correct solutions)"""
    correct = [verdict for label, verdict in pairs if label]
    return sum(not verdict for verdict in correct), len(correct)


def cohen_kappa(pairs: Sequence[Pair]) -> float | None:
    """(p_o - p_e) / (1 - p_e). None if it is not defined: no pairs, or both raters gave one and the same value."""
    n = len(pairs)
    if n == 0:
        return None
    # Whole numbers until the last step, so that p_e = 1 is recognised exactly.
    same = sum(label == verdict for label, verdict in pairs)
    label_yes = sum(label for label, _ in pairs)
    verdict_yes = sum(verdict for _, verdict in pairs)
    by_chance = label_yes * verdict_yes + (n - label_yes) * (n - verdict_yes)  # p_e * n^2
    if by_chance == n * n:
        return None
    return (same * n - by_chance) / (n * n - by_chance)


def wilson(successes: int, n: int, z: float = 1.959963984540054) -> Interval | None:
    """Wilson score interval for a proportion, 95 % by default."""
    if n == 0:
        return None
    p = successes / n
    centre = p + z * z / (2 * n)
    half = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    scale = 1 + z * z / n
    low = 0.0 if successes == 0 else (centre - half) / scale
    high = 1.0 if successes == n else (centre + half) / scale
    return low, high


def cluster_bootstrap(
    clusters: Sequence[Sequence[Pair]],
    statistic: Callable[[Sequence[Pair]], float | None],
    draws: int = 10_000,
    seed: int = 20261228,
) -> Interval | None:
    """95 % percentile interval that resamples whole clusters (problems), not single solutions.

    Draws in which the statistic is not defined are skipped. None if that is more than 1 in 20.
    """
    if not clusters:
        return None
    rng = random.Random(seed)
    values = []
    for _ in range(draws):
        sample = [pair for cluster in rng.choices(clusters, k=len(clusters)) for pair in cluster]
        value = statistic(sample)
        if value is not None:
            values.append(value)
    if len(values) < 0.95 * draws:
        return None
    values.sort()
    return values[int(0.025 * (len(values) - 1))], values[int(0.975 * (len(values) - 1) + 0.5)]


def mcnemar_exact(only_first: int, only_second: int) -> float:
    """Two-sided exact p-value from the two counts of discordant pairs."""
    n = only_first + only_second
    if n == 0:
        return 1.0
    tail = sum(comb(n, k) for k in range(min(only_first, only_second) + 1)) / 2**n
    return min(1.0, 2 * tail)


def pair_disagreement(verdicts: Sequence[bool | None]) -> float | None:
    """The chance that two different valid answers about one solution are not the same. None below two answers."""
    accepts = sum(v is True for v in verdicts)
    rejects = sum(v is False for v in verdicts)
    n = accepts + rejects
    if n < 2:
        return None
    return accepts * rejects / comb(n, 2)


def single_answer_error(label: bool, by_solution: Sequence[Sequence[bool | None]]) -> float | None:
    """The error rate to expect if every solution with this label had been asked about once, not several times.

    The mean over solutions of the share of valid answers that are not the label.
    """
    shares = []
    for verdicts in by_solution:
        valid = [v for v in verdicts if v is not None]
        if valid:
            shares.append(sum(v != label for v in valid) / len(valid))
    return sum(shares) / len(shares) if shares else None
