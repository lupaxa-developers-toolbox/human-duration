"""Command-line interface for human-duration."""

from __future__ import annotations

import argparse
import sys

from lupaxa.human_duration.duration import human_duration
from lupaxa.human_duration.version import get_version


def main(argv: list[str] | None = None) -> int:
    """Parse arguments, print a formatted duration, and return an exit code."""
    parser = argparse.ArgumentParser(prog="human-duration", description="Format a duration in seconds as human-readable text.")
    parser.add_argument("--version", action="version", version=get_version())
    parser.add_argument("--style", choices=("compact", "short", "full"), default="compact")
    parser.add_argument("seconds", help="Duration in seconds")
    args = parser.parse_args(argv)
    try:
        seconds = float(args.seconds)
        print(human_duration(seconds, style=args.style))
    except (TypeError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0
