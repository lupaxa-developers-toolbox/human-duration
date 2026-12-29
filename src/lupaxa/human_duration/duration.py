"""Convert a duration to human-readable text."""

from __future__ import annotations

import math
from datetime import timedelta

_STYLES = frozenset({"compact", "short", "full"})
_UNITS = (
    (31_536_000, "year", "years", "y"),
    (86_400, "day", "days", "d"),
    (3_600, "hour", "hours", "h"),
    (60, "minute", "minutes", "m"),
)
_CARRY_LIMITS = (0, 365, 24, 60)


def human_duration(value: int | float | timedelta, style: str = "compact") -> str:
    """Return a human-readable duration for seconds, a float, or a timedelta."""
    if style not in _STYLES:
        raise ValueError(f"unknown style: {style}")
    seconds = _as_seconds(value)
    parts = _split(seconds)
    return _format(parts, style, seconds == 0)


def _as_seconds(value: int | float | timedelta) -> float:
    if isinstance(value, bool) or not isinstance(value, int | float | timedelta):
        raise TypeError("value must be int, float, or datetime.timedelta")
    seconds = value.total_seconds() if isinstance(value, timedelta) else float(value)
    if not math.isfinite(seconds) or seconds < 0:
        raise ValueError("value must be a finite, non-negative number of seconds")
    return 0.0 if seconds == 0 else seconds


def _split(seconds: float) -> list[tuple[float, str, str, str]]:
    remaining = seconds
    counts: list[int] = []
    for size, _singular, _plural, _short in _UNITS:
        count = int(remaining // size)
        remaining -= count * size
        counts.append(count)
    remaining = _carry_rounded_seconds(counts, remaining)
    parts = [(float(counts[index]), singular, plural, short) for index, (_size, singular, plural, short) in enumerate(_UNITS)]
    parts.append((remaining, "second", "seconds", "s"))
    return parts


def _carry_rounded_seconds(counts: list[int], seconds: float) -> float:
    seconds = float(f"{seconds:.6f}")
    if seconds < 60:
        return seconds
    counts[-1] += 1
    for index in range(len(counts) - 1, 0, -1):
        if counts[index] < _CARRY_LIMITS[index]:
            break
        counts[index] -= _CARRY_LIMITS[index]
        counts[index - 1] += 1
    return 0.0


def _format_seconds(seconds: float) -> str:
    return f"{seconds:.6f}".rstrip("0").rstrip(".")


def _part_text(count: float, singular: str, plural: str, short: str, style: str) -> str:
    number = _format_seconds(count) if singular == "second" else str(int(count))
    if style == "short":
        return f"{number} {short}"
    name = singular if number == "1" else plural
    return f"{number} {name}"


def _include_part(count: float, singular: str, style: str) -> bool:
    if singular == "second":
        return _format_seconds(count) != "0"
    return count != 0


def _format(parts: list[tuple[float, str, str, str]], style: str, is_zero: bool) -> str:
    chosen = parts if style == "full" else [part for part in parts if _include_part(part[0], part[1], style)]
    if not chosen:
        chosen = [parts[-1]]
    texts = [_part_text(count, singular, plural, short, style) for count, singular, plural, short in chosen]
    if is_zero and style != "full":
        texts = [_part_text(0, "second", "seconds", "s", style)]
    if len(texts) == 1:
        return texts[0]
    joiner = " & " if style == "short" else " and "
    if len(texts) == 2:
        return f"{texts[0]}{joiner}{texts[1]}"
    return f"{', '.join(texts[:-1])}{joiner}{texts[-1]}"
