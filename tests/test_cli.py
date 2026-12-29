"""CLI tests for human-duration."""

from __future__ import annotations

import pytest

from lupaxa.human_duration.cli import main
from lupaxa.human_duration.version import get_version


def test_cli_prints_compact(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["3661"]) == 0
    assert capsys.readouterr().out == "1 hour, 1 minute and 1 second\n"


def test_cli_short_style(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["--style", "short", "3661"]) == 0
    assert capsys.readouterr().out == "1 h, 1 m & 1 s\n"


def test_cli_full_fraction(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["--style", "full", "1.5"]) == 0
    assert capsys.readouterr().out == "0 years, 0 days, 0 hours, 0 minutes and 1.5 seconds\n"


def test_cli_version(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc:
        main(["--version"])
    assert exc.value.code == 0
    assert get_version() in capsys.readouterr().out


def test_cli_help(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc:
        main(["--help"])
    assert exc.value.code == 0
    assert "human-duration" in capsys.readouterr().out


def test_cli_negative_exits_1(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["--", "-1"]) == 1
    err = capsys.readouterr().err
    assert err


def test_cli_unparsable_exits_1(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["nope"]) == 1
    assert capsys.readouterr().err
