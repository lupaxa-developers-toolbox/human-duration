"""Behaviour tests for lupaxa.human_duration.human_duration."""

from __future__ import annotations

from datetime import timedelta

import pytest

from lupaxa.human_duration import human_duration


@pytest.mark.parametrize(
    ("value", "style", "expected"),
    [
        (3661, "compact", "1 hour, 1 minute and 1 second"),
        (3661, "short", "1 h, 1 m & 1 s"),
        (3661, "full", "0 years, 0 days, 1 hour, 1 minute and 1 second"),
        (1.5, "compact", "1.5 seconds"),
        (1.5, "short", "1.5 s"),
        (1.5, "full", "0 years, 0 days, 0 hours, 0 minutes and 1.5 seconds"),
        (0, "compact", "0 seconds"),
        (0, "short", "0 s"),
        (0, "full", "0 years, 0 days, 0 hours, 0 minutes and 0 seconds"),
        (31543213, "compact", "1 year, 2 hours and 13 seconds"),
        (31543213, "short", "1 y, 2 h & 13 s"),
        (31543213, "full", "1 year, 0 days, 2 hours, 0 minutes and 13 seconds"),
        (1000 * 31536000, "compact", "1000 years"),
        (1, "compact", "1 second"),
        (60, "compact", "1 minute"),
        (3600, "compact", "1 hour"),
        (86400, "compact", "1 day"),
        (31536000, "compact", "1 year"),
    ],
)
def test_human_duration_formats(value: int | float, style: str, expected: str) -> None:
    assert human_duration(value, style=style) == expected


def test_default_style_is_compact() -> None:
    assert human_duration(3661) == "1 hour, 1 minute and 1 second"


def test_timedelta_fraction() -> None:
    assert human_duration(timedelta(seconds=1.5)) == "1.5 seconds"


def test_bool_raises_type_error() -> None:
    with pytest.raises(TypeError):
        human_duration(True)


@pytest.mark.parametrize("value", ["1", None, object()])
def test_invalid_types_raise_type_error(value: object) -> None:
    with pytest.raises(TypeError):
        human_duration(value)  # type: ignore[arg-type]


@pytest.mark.parametrize("value", [-1, -0.5, timedelta(seconds=-1), float("nan"), float("inf"), float("-inf")])
def test_invalid_values_raise_value_error(value: float | timedelta) -> None:
    with pytest.raises(ValueError):
        human_duration(value)


def test_unknown_style_raises_value_error() -> None:
    with pytest.raises(ValueError):
        human_duration(1, style="tiny")


@pytest.mark.parametrize(
    ("style", "expected"),
    [
        ("compact", "0 seconds"),
        ("short", "0 s"),
        ("full", "0 years, 0 days, 0 hours, 0 minutes and 0 seconds"),
    ],
)
def test_negative_zero_formats_as_zero(style: str, expected: str) -> None:
    assert human_duration(-0.0, style=style) == expected


def test_compact_skips_formatted_zero_seconds_near_minute() -> None:
    assert human_duration(60.0000004) == "1 minute"


def test_compact_skips_formatted_zero_seconds_near_year() -> None:
    assert human_duration(31536000.0000004) == "1 year"


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (59.9999996, "1 minute"),
        (119.9999996, "2 minutes"),
        (3599.9999996, "1 hour"),
    ],
)
def test_compact_carries_seconds_remainder_that_rounds_to_sixty(value: float, expected: str) -> None:
    assert human_duration(value) == expected


def test_full_carries_seconds_remainder_that_rounds_to_sixty() -> None:
    assert human_duration(119.9999996, style="full") == "0 years, 0 days, 0 hours, 2 minutes and 0 seconds"
