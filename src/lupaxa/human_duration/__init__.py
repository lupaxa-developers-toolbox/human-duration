"""Format a duration in seconds as human-readable text."""

from lupaxa.human_duration.duration import human_duration
from lupaxa.human_duration.version import __version__, get_version

__all__ = ["__version__", "get_version", "human_duration"]
