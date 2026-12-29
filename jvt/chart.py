"""One chart: every single answer against the label. Plain SVG, no packages."""
from __future__ import annotations

from html import escape

SURFACE, INK, SOFT_INK, LINE = "#ffffff", "#191919", "#666666", "#e7e7e7"
STYLES = {
    "right": ("#c2c2c2", "same as the tests"),
    "false accept": ("#f47230", "accepts a wrong solution"),
    "false reject": ("#257de0", "rejects a correct solution"),
    "invalid": (None, "invalid answer"),
}
SIZE, GAP, ROW, LEFT, TOP = 13, 2, 21, 218, 112


def state(label: bool, verdict: bool | None) -> str:
    if verdict is None:
        return "invalid"
    if verdict == label:
        return "right"
    return "false accept" if verdict else "false reject"


def square(x: float, y: float, kind: str, title: str = "") -> str:
    color = STYLES[kind][0]
    paint = f'fill="{color}"' if color else f'fill="{SURFACE}" stroke="{SOFT_INK}" stroke-width="1.5"'
    inset = 0 if color else 0.75
    tip = f"<title>{escape(title)}</title>" if title else ""
    side = SIZE - 2 * inset
    return f'<rect x="{x + inset}" y="{y + inset}" width="{side}" height="{side}" rx="2" {paint}>{tip}</rect>'


def text(x: float, y: float, words: str, color: str = INK, extra: str = "") -> str:
    return f'<text x="{x}" y="{y}" fill="{color}" {extra}>{escape(words)}</text>'


def answers_chart(title: str, solutions: list, votes: dict) -> str:
    """`votes`: (judge, rubric) -> (problem, solution) -> list of verdicts."""
    repeats = max((len(v) for by_solution in votes.values() for v in by_solution.values()), default=0)
    judges = list(dict.fromkeys(judge for judge, _ in votes))
    cell = repeats * (SIZE + GAP) + 16
    columns, x = {}, LEFT
    body = []
    for judge in judges:
        body.append(text(x, TOP - 28, judge, extra='font-weight="600"'))
        for key in (key for key in votes if key[0] == judge):
            columns[key] = x
            body.append(text(x, TOP - 10, key[1].split("-", 1)[0].upper() + " " + key[1].split("-", 1)[1], SOFT_INK,
                             'font-size="11"'))
            x += max(cell, 100)
        x += 14
    # The legend can be wider than the grid of a single judge.
    legend, right = [], 16
    for kind, (_, words) in STYLES.items():
        legend += [square(right, 40, kind), text(right + SIZE + 6, 51, words, SOFT_INK)]
        right += SIZE + 26 + 6.6 * len(words)
    width, y, previous = max(x, round(right)), TOP, None
    for solution in solutions:
        if solution.problem != previous:
            y += 8 if previous is None else 16
            body.append(f'<line x1="16" x2="{width - 16}" y1="{y - 6}" y2="{y - 6}" stroke="{LINE}"/>')
            body.append(text(16, y + 11, solution.problem, extra='font-weight="600"'))
            previous = solution.problem
        body.append(text(LEFT - 14, y + 11, solution.kind, SOFT_INK, 'text-anchor="end"'))
        for (judge, rubric), start in columns.items():
            for i, verdict in enumerate(votes[judge, rubric].get((solution.problem, solution.name), [])):
                kind = state(solution.is_correct, verdict)
                tip = f"{judge}, {rubric}, {solution.key}, answer {i + 1}: {STYLES[kind][1]}"
                body.append(square(start + i * (SIZE + GAP), y, kind, tip))
        y += ROW
    height = y + 14
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
        f'font-family="system-ui, -apple-system, Segoe UI, sans-serif" font-size="12.5" role="img" '
        f'aria-label="{escape(title)}">',
        f'<rect width="{width}" height="{height}" fill="{SURFACE}"/>',
        text(16, 25, title, extra='font-size="15" font-weight="600"'),
        *legend, *body, "</svg>",
    ]) + "\n"
