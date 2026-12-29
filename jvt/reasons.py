"""Why single answers differ from the label. Read by hand (see README for whose), stored in analysis/reasons.json."""
from __future__ import annotations

import json
from pathlib import Path

from .problems import ROOT

FILE = ROOT / "analysis" / "reasons.json"


DISPUTED = ROOT / "analysis" / "disputed.json"


def load_disputed(path: Path = DISPUTED) -> dict[str, str]:
    """problem/solution -> why its label "correct" is doubtful"""
    return json.loads(path.read_text("utf-8")) if path.exists() else {}


def answer_id(record: dict) -> str:
    return "/".join(str(record[part]) for part in ("judge", "problem", "solution", "rubric", "repeat"))


def load_reasons(path: Path = FILE) -> tuple[dict[str, str], dict[str, str]]:
    """(reason -> what it means, answer id -> reason)"""
    if not path.exists():
        return {}, {}
    data = json.loads(path.read_text("utf-8"))
    by_answer: dict[str, str] = {}
    for reason, ids in data["answers"].items():
        if reason not in data["reasons"]:
            raise ValueError(f"unknown reason {reason}")
        for one in ids:
            if one in by_answer:
                raise ValueError(f"{one} has two reasons")
            by_answer[one] = reason
    return data["reasons"], by_answer
